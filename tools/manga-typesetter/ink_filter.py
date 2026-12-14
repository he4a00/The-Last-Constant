#!/usr/bin/env python3
"""
Japanese Print-Manga Ink & 45-Degree Halftone Screentone Post-Processor.

Removes digital/AI gray softness and glossy gradients from raw B&W artwork by:
  1. Extracting crisp pure-black G-pen ink lines and deep shadows.
  2. Locking highlights to clean manga paper white.
  3. Converting mid-tone grays into authentic 45-degree dot halftone screentones.

Zero external APIs. Pure Pillow + math.
"""

from __future__ import annotations

import math
from PIL import Image, ImageEnhance, ImageOps


def apply_manga_ink_pass(
    img: Image.Image,
    mode: str = "halftone_seinen",
    dot_spacing: int = 6,
) -> Image.Image:
    """
    Apply a Japanese print-manga finishing pass to an RGB/RGBA image.

    Modes:
      - "none":            No change.
      - "clean_ink":       Crisp B&W contrast boost (locks blacks/whites, no halftone dots).
      - "halftone_seinen": Register A — crisp ink + subtle 45-degree halftone screentones.
      - "register_b":      Register B — heavier black-ink shadows + tighter high-contrast halftones.
    """
    if mode == "none":
        return img

    has_alpha = img.mode == "RGBA"
    alpha = img.split()[3] if has_alpha else None

    gray = ImageOps.grayscale(img.convert("RGB"))
    # Gentle contrast stretch so blacks are true ink and paper is pure white
    if mode == "register_b":
        gray = ImageOps.autocontrast(gray, cutoff=(4, 3))
        gray = ImageEnhance.Contrast(gray).enhance(1.35)
        black_cut, white_cut = 58, 224
    else:
        gray = ImageOps.autocontrast(gray, cutoff=(2, 2))
        gray = ImageEnhance.Contrast(gray).enhance(1.18)
        black_cut, white_cut = 42, 232

    if mode == "clean_ink":
        lut = [
            0 if i <= black_cut else (255 if i >= white_cut else int((i - black_cut) * 255 / (white_cut - black_cut)))
            for i in range(256)
        ]
        out_gray = gray.point(lut)
        out = out_gray.convert("RGBA" if has_alpha else "RGB")
        if has_alpha and alpha is not None:
            out.putalpha(alpha)
        return out

    # Authentic 45-degree Japanese screentone halftone for midtones
    w, h = gray.size
    src = gray.load()
    out_gray = Image.new("L", (w, h), 255)
    dst = out_gray.load()

    # Precompute small repeating 45-degree rotated halftone tile for fast pure-Python processing
    period = max(4, dot_spacing)
    tile_size = period * 2
    cos45 = math.sqrt(0.5)
    tile = [[0.0] * tile_size for _ in range(tile_size)]
    for ty in range(tile_size):
        for tx in range(tile_size):
            rx = (tx * cos45 - ty * cos45) / period
            ry = (tx * cos45 + ty * cos45) / period
            fx = rx - math.floor(rx) - 0.5
            fy = ry - math.floor(ry) - 0.5
            # Normalized distance from dot center [0..1]
            dist = math.hypot(fx, fy) * 1.41421356
            tile[ty][tx] = min(1.0, max(0.0, dist))

    # Blend halftone with crisp ink preservation:
    # - Very dark pixels -> pure black ink (0)
    # - Very bright pixels -> pure paper white (255)
    # - Midtones -> crisp halftone dot pattern (black dot or white paper)
    mid_span = float(white_cut - black_cut)
    for y in range(h):
        row_tile = tile[y % tile_size]
        for x in range(w):
            v = src[x, y]
            if v <= black_cut:
                dst[x, y] = 0
            elif v >= white_cut:
                dst[x, y] = 255
            else:
                norm = (v - black_cut) / mid_span  # 0 = dark, 1 = light
                # Darker midtones get larger black dots
                threshold = 1.0 - norm
                dst[x, y] = 0 if row_tile[x % tile_size] < threshold else 255

    # Soften 20% with clean_ink gray so ultra-fine facial lineart stays razor-smooth
    clean_lut = [
        0 if i <= black_cut else (255 if i >= white_cut else int((i - black_cut) * 255 / (white_cut - black_cut)))
        for i in range(256)
    ]
    clean = gray.point(clean_lut)
    blended = Image.blend(out_gray, clean, alpha=0.28)

    out = blended.convert("RGBA" if has_alpha else "RGB")
    if has_alpha and alpha is not None:
        out.putalpha(alpha)
    return out
