#!/usr/bin/env python3
"""
The Last Constant — Manga Page Typesetter, Lettering & CBZ/PDF Exporter

Composites clean, text-free manga page artwork with authentic Japanese manga
speech bubbles, narration boxes, stylized SFX, and exports print/web PNGs,
PDF chapter books, and CBZ comic archives.

Usage:
    python3 tools/manga-typesetter/typeset.py build <chapter_spec.json> --out <output_dir>
    python3 tools/manga-typesetter/typeset.py demo --out /tmp/manga_demo
"""

from __future__ import annotations

import argparse
import json
import math
import os
import textwrap
import zipfile
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

from ink_filter import apply_manga_ink_pass

# Preferred studio manga fonts on Linux (fallbacks included)
FONT_CANDIDATES = {
    "dialogue": [
        "/usr/share/fonts/opentype/comic-neue/ComicNeue-Bold.otf",
        "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ],
    "shout": [
        "/usr/share/fonts/opentype/comic-neue/ComicNeue-BoldItalic.otf",
        "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
    ],
    "whisper": [
        "/usr/share/fonts/opentype/comic-neue/ComicNeue-Italic.otf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf",
    ],
    "narration": [
        "/usr/share/fonts/opentype/ebgaramond/EBGaramond12-Bold.otf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    ],
    "cosmic_narration": [
        "/usr/share/fonts/opentype/ebgaramond/EBGaramond12-Regular.otf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    ],
    "sfx": [
        "/usr/share/fonts/truetype/cabinsketch/CabinSketch-Bold.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
    ],
    "title": [
        "/usr/share/fonts/opentype/ebgaramond/EBGaramond12-Bold.otf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    ],
}


def load_font(role: str, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in FONT_CANDIDATES.get(role, FONT_CANDIDATES["dialogue"]):
        if os.path.exists(path):
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def wrap_text_to_width(
    text: str, font: ImageFont.FreeTypeFont, max_width: int, draw: ImageDraw.ImageDraw
) -> list[str]:
    """Word-wrap text cleanly to fit inside max_width pixels."""
    words = text.split()
    if not words:
        return [""]
    lines: list[str] = []
    current = words[0]
    for word in words[1:]:
        test = f"{current} {word}"
        bbox = draw.textbbox((0, 0), test, font=font)
        if (bbox[2] - bbox[0]) <= max_width:
            current = test
        else:
            lines.append(current)
            current = word
    lines.append(current)
    return lines


def draw_centered_multiline(
    draw: ImageDraw.ImageDraw,
    lines: list[str],
    cx: float,
    cy: float,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int, int],
    line_spacing: float = 1.22,
) -> None:
    """Draw optically centered multi-line text around (cx, cy)."""
    heights = []
    widths = []
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        widths.append(bbox[2] - bbox[0])
        heights.append(bbox[3] - bbox[1])
    base_h = max(heights) if heights else 20
    step_h = base_h * line_spacing
    total_h = step_h * (len(lines) - 1) + base_h
    y = cy - total_h / 2.0
    for line, w in zip(lines, widths):
        x = cx - w / 2.0
        draw.text((x, y), line, font=font, fill=fill)
        y += step_h


def draw_speech_bubble(
    layer: Image.Image,
    bubble: dict[str, Any],
    scale: int = 2,
) -> None:
    """
    Draw supersampled manga speech/narration/shout/whisper bubble onto RGBA layer.
    Coordinates in `bubble` are normalized [0.0..1.0] relative to page dimensions.
    """
    w_px, h_px = layer.size
    btype = bubble.get("type", "speech")
    text = bubble.get("text", "").strip()
    # Natural mixed-case for calm speech & whispers; ALL CAPS reserved strictly for shouts!
    default_upper = (btype == "shout")
    if bubble.get("uppercase", default_upper):
        text = text.upper()

    cx = bubble["x"] * w_px
    cy = bubble["y"] * h_px
    bw = bubble.get("w", 0.22) * w_px
    bh = bubble.get("h", 0.14) * h_px
    base_default = max(25, int(w_px * 0.020)) if btype in ("narration", "cosmic_narration") else max(23, int(w_px * 0.018))
    font_size = int(bubble.get("font_size", base_default))
    # Give Comic Neue & EB Garamond comfortable visual optical weight
    if btype in ("speech", "shout", "whisper") and "font_size" in bubble:
        font_size = int(font_size * 1.24)
    elif btype in ("narration", "cosmic_narration") and "font_size" not in bubble:
        font_size = int(w_px * 0.0205)

    # Work on a 2x supersampled patch for razor-clean curves
    pad = int(max(bw, bh) * 0.85) + 80
    x0 = max(0, int(cx - bw / 2 - pad))
    y0 = max(0, int(cy - bh / 2 - pad))
    x1 = min(w_px, int(cx + bw / 2 + pad))
    y1 = min(h_px, int(cy + bh / 2 + pad))
    pw, ph = (x1 - x0) * scale, (y1 - y0) * scale
    if pw <= 0 or ph <= 0:
        return

    patch = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    d = ImageDraw.Draw(patch)

    lcx = (cx - x0) * scale
    lcy = (cy - y0) * scale
    lbw = bw * scale
    lbh = bh * scale
    stroke = max(4, int(w_px * 0.0022 * scale))

    rect = [lcx - lbw / 2, lcy - lbh / 2, lcx + lbw / 2, lcy + lbh / 2]

    if btype == "speech":
        tail = bubble.get("tail")
        if tail:
            tx = (tail[0] * w_px - x0) * scale
            ty = (tail[1] * h_px - y0) * scale
            angle = math.atan2(ty - lcy, tx - lcx)
            perp = angle + math.pi / 2.0
            base_half = min(lbw, lbh) * 0.10
            bx1 = lcx + math.cos(perp) * base_half
            by1 = lcy + math.sin(perp) * base_half
            bx2 = lcx - math.cos(perp) * base_half
            by2 = lcy - math.sin(perp) * base_half
            d.polygon([(bx1, by1), (tx, ty), (bx2, by2)], fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=stroke)

        d.ellipse(rect, fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=stroke)
        if tail:
            tx = (tail[0] * w_px - x0) * scale
            ty = (tail[1] * h_px - y0) * scale
            angle = math.atan2(ty - lcy, tx - lcx)
            perp = angle + math.pi / 2.0
            base_half = min(lbw, lbh) * 0.08
            bx1 = lcx + math.cos(perp) * base_half
            by1 = lcy + math.sin(perp) * base_half
            bx2 = lcx - math.cos(perp) * base_half
            by2 = lcy - math.sin(perp) * base_half
            mid_x = lcx + (tx - lcx) * 0.62
            mid_y = lcy + (ty - lcy) * 0.62
            d.polygon([(bx1, by1), (mid_x, mid_y), (bx2, by2)], fill=(255, 255, 255, 255))

    elif btype == "shout":
        spikes = int(bubble.get("spikes", 18))
        pts = []
        rx = lbw / 2.0
        ry = lbh / 2.0
        for i in range(spikes * 2):
            theta = (math.pi * i) / spikes
            mult = 1.18 if i % 2 == 0 else 0.84
            pts.append((lcx + math.cos(theta) * rx * mult, lcy + math.sin(theta) * ry * mult))
        d.polygon(pts, fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=stroke)

    elif btype == "whisper":
        d.ellipse(rect, fill=(255, 255, 255, 245))
        steps = 44
        rx, ry = lbw / 2.0, lbh / 2.0
        for i in range(0, steps, 2):
            a0 = 2 * math.pi * i / steps
            a1 = 2 * math.pi * (i + 1) / steps
            p0 = (lcx + math.cos(a0) * rx, lcy + math.sin(a0) * ry)
            p1 = (lcx + math.cos(a1) * rx, lcy + math.sin(a1) * ry)
            d.line([p0, p1], fill=(0, 0, 0, 255), width=max(2, stroke - 1))

    elif btype == "narration":
        d.rectangle(rect, fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=stroke)

    elif btype == "cosmic_narration":
        d.rectangle(rect, fill=(10, 10, 12, 255), outline=(255, 255, 255, 255), width=max(2, stroke // 2))

    role_map = {
        "speech": "dialogue",
        "shout": "shout",
        "whisper": "whisper",
        "narration": "narration",
        "cosmic_narration": "cosmic_narration",
    }
    font = load_font(role_map.get(btype, "dialogue"), font_size * scale)
    pad_ratio = 0.74 if btype in ("speech", "whisper") else (0.64 if btype == "shout" else 0.86)
    lines = wrap_text_to_width(text, font, int(lbw * pad_ratio), d)
    text_fill = (255, 255, 255, 255) if btype == "cosmic_narration" else (12, 12, 14, 255)
    draw_centered_multiline(d, lines, lcx, lcy, font, fill=text_fill, line_spacing=1.24)

    down = patch.resize((x1 - x0, y1 - y0), Image.Resampling.LANCZOS)
    layer.alpha_composite(down, (x0, y0))


def draw_sfx(layer: Image.Image, sfx: dict[str, Any]) -> None:
    """
    Draw hand-inked manga battle/motion/ambient SFX using Cabin Sketch Bold
    with subtle character-by-character dynamic jitter, crisp white/black halo,
    and optional kinetic speed-slash cuts.
    """
    w_px, h_px = layer.size
    text = sfx.get("text", "")
    if not text:
        return
    cx = int(sfx["x"] * w_px)
    cy = int(sfx["y"] * h_px)
    size = int(sfx.get("size", max(46, int(w_px * 0.045))))
    angle = float(sfx.get("angle", -12))
    inverted = bool(sfx.get("inverted", False))
    style = sfx.get("style", "impact")  # "impact" | "motion" | "ambient" | "cosmic"

    fill = (255, 255, 255, 255) if (inverted or style == "cosmic") else (12, 12, 14, 255)
    stroke_fill = (12, 12, 14, 255) if (inverted or style == "cosmic") else (255, 255, 255, 255)
    halo_w = max(5, size // 8)

    # Render character-by-character for organic hand-inked manga energy!
    char_imgs = []
    total_w = 0
    max_h = 0
    for idx, ch in enumerate(text):
        # Dynamic letter scale & tilt (energetic on impact/motion, gentle on ambient)
        scale_var = 1.0 + (0.09 if (style == "impact" and idx % 2 == 0) else (-0.04 if style == "impact" else 0.0))
        ch_size = max(18, int(size * scale_var))
        font = load_font("sfx", ch_size)
        probe = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
        bb = probe.textbbox((0, 0), ch, font=font, stroke_width=halo_w)
        cw = max(14, bb[2] - bb[0] + halo_w * 2 + 12)
        ch_h = max(24, bb[3] - bb[1] + halo_w * 2 + 16)
        c_img = Image.new("RGBA", (cw, ch_h), (0, 0, 0, 0))
        cd = ImageDraw.Draw(c_img)
        cd.text(
            (halo_w + 4, halo_w + 4 - bb[1]),
            ch,
            font=font,
            fill=fill,
            stroke_width=halo_w,
            stroke_fill=stroke_fill,
        )
        ch_tilt = ((idx % 3) - 1) * (4.5 if style in ("impact", "motion") else 1.5)
        if ch_tilt != 0:
            c_img = c_img.rotate(ch_tilt, resample=Image.Resampling.BICUBIC, expand=True)
        char_imgs.append(c_img)
        total_w += int(c_img.width * 0.88)
        max_h = max(max_h, c_img.height)

    stamp = Image.new("RGBA", (total_w + 48, max_h + 48), (0, 0, 0, 0))
    cur_x = 24
    for idx, c_img in enumerate(char_imgs):
        y_jit = ((idx % 2) * 6 - 3) if style in ("impact", "motion") else 0
        stamp.alpha_composite(c_img, (cur_x, (stamp.height - c_img.height) // 2 + y_jit))
        cur_x += int(c_img.width * 0.88)

    # Add razor kinetic ink-slash across impact/cosmic battle SFX
    if style in ("impact", "cosmic") and size >= 52:
        sd = ImageDraw.Draw(stamp)
        sy = int(stamp.height * 0.46)
        sd.line([(12, sy + 6), (stamp.width - 12, sy - 8)], fill=stroke_fill, width=max(2, size // 26))

    rotated = stamp.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
    rw, rh = rotated.size
    layer.alpha_composite(rotated, (cx - rw // 2, cy - rh // 2))


def render_page(page_spec: dict[str, Any], base_dir: Path, default_size: tuple[int, int]) -> Image.Image:
    art_rel = page_spec.get("art")
    if art_rel and (base_dir / art_rel).exists():
        canvas = Image.open(base_dir / art_rel).convert("RGBA")
        if page_spec.get("resize_to_target", False):
            canvas = canvas.resize(default_size, Image.Resampling.LANCZOS)
        ink_mode = page_spec.get("ink_pass", "none")
        if ink_mode and ink_mode != "none":
            canvas = apply_manga_ink_pass(canvas, mode=ink_mode)
    else:
        # Clean white manga paper canvas + optional wireframe panels for Nēmu thumbnailing
        canvas = Image.new("RGBA", default_size, (255, 255, 255, 255))
        draw = ImageDraw.Draw(canvas)
        w, h = default_size
        margin_x, margin_y = int(w * 0.05), int(h * 0.045)
        for panel in page_spec.get("panels", []):
            px0 = int(margin_x + panel["x"] * (w - 2 * margin_x))
            py0 = int(margin_y + panel["y"] * (h - 2 * margin_y))
            px1 = int(px0 + panel["w"] * (w - 2 * margin_x))
            py1 = int(py0 + panel["h"] * (h - 2 * margin_y))
            bg = (22, 22, 26, 255) if panel.get("register") == "B" else (246, 246, 248, 255)
            draw.rectangle([px0, py0, px1, py1], fill=bg, outline=(12, 12, 14, 255), width=max(4, w // 320))
            label = panel.get("label", "")
            if label:
                f = load_font("dialogue", max(18, w // 68))
                lfill = (220, 220, 225, 255) if panel.get("register") == "B" else (95, 95, 105, 255)
                draw.text((px0 + 18, py0 + 14), label, font=f, fill=lfill)

    overlay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    for sfx in page_spec.get("sfx", []):
        draw_sfx(overlay, sfx)
    for bubble in page_spec.get("bubbles", []):
        draw_speech_bubble(overlay, bubble)

    canvas.alpha_composite(overlay)
    return canvas.convert("RGB")


def export_chapter(spec_path: Path, out_dir: Path) -> None:
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    out_dir.mkdir(parents=True, exist_ok=True)
    pages_dir = out_dir / "pages"
    pages_dir.mkdir(parents=True, exist_ok=True)

    width = int(spec.get("width", 1600))
    height = int(spec.get("height", 2400))
    chapter_slug = spec.get("slug", spec_path.stem)

    rendered_paths: list[Path] = []
    pil_pages: list[Image.Image] = []

    for idx, page_spec in enumerate(spec.get("pages", []), start=1):
        img = render_page(page_spec, spec_path.parent, (width, height))
        page_file = pages_dir / f"page_{idx:02d}.png"
        img.save(page_file, format="PNG", optimize=True)
        rendered_paths.append(page_file)
        pil_pages.append(img)

    if not pil_pages:
        raise ValueError("No pages defined in chapter spec.")

    # Export CBZ comic archive
    cbz_path = out_dir / f"{chapter_slug}.cbz"
    with zipfile.ZipFile(cbz_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for p in rendered_paths:
            zf.write(p, arcname=p.name)

    # Export PDF chapter book
    pdf_path = out_dir / f"{chapter_slug}.pdf"
    pil_pages[0].save(pdf_path, save_all=True, append_images=pil_pages[1:], resolution=300.0)

    print(f"Exported {len(pil_pages)} pages -> {pages_dir}")
    print(f"CBZ archive: {cbz_path}")
    print(f"PDF book:    {pdf_path}")


def run_demo(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    demo_spec = {
        "slug": "chapter_01_demo_nemu",
        "width": 1600,
        "height": 2400,
        "pages": [
            {
                "panels": [
                    {"x": 0.0, "y": 0.0, "w": 1.0, "h": 0.66, "register": "B", "label": "P1 [REGISTER B]: SKY FRACTURING OVER MERIDIAN (41 YEARS AGO)"},
                    {"x": 0.0, "y": 0.69, "w": 1.0, "h": 0.31, "register": "A", "label": "P2 [REGISTER A]: WET IRON TRAM RAIL SPARKING AT DAWN"},
                ],
                "bubbles": [
                    {
                        "type": "cosmic_narration",
                        "x": 0.72,
                        "y": 0.12,
                        "w": 0.42,
                        "h": 0.09,
                        "text": "Forty-one years after the sky broke open over Meridian...",
                    },
                    {
                        "type": "narration",
                        "x": 0.28,
                        "y": 0.88,
                        "w": 0.44,
                        "h": 0.08,
                        "text": "...most people treated a dry morning as a minor convenience.",
                    },
                ],
                "sfx": [
                    {"text": "KSHH—", "x": 0.76, "y": 0.81, "size": 76, "angle": -10, "inverted": False}
                ],
            }
        ],
    }
    spec_file = out_dir / "demo_spec.json"
    spec_file.write_text(json.dumps(demo_spec, indent=2), encoding="utf-8")
    export_chapter(spec_file, out_dir)


def main() -> None:
    parser = argparse.ArgumentParser(description="The Last Constant Manga Typesetter & CBZ/PDF Exporter")
    sub = parser.add_subparsers(dest="cmd", required=True)

    b = sub.add_parser("build", help="Render lettered pages, CBZ, and PDF from a chapter JSON spec")
    b.add_argument("spec", type=Path, help="Path to chapter JSON spec")
    b.add_argument("--out", type=Path, required=True, help="Output directory")

    d = sub.add_parser("demo", help="Generate a 1-page Nemu layout demo + CBZ/PDF smoke test")
    d.add_argument("--out", type=Path, required=True, help="Output directory")

    args = parser.parse_args()
    if args.cmd == "build":
        export_chapter(args.spec, args.out)
    elif args.cmd == "demo":
        run_demo(args.out)


if __name__ == "__main__":
    main()
