# Manga Typesetter & CBZ/PDF Exporter

Zero-slop lettering pipeline for *The Last Constant*. Keeps all generated artwork **100% text-free** and composites crisp, supersampled Japanese manga speech bubbles, narration boxes, angled SFX, and exports ready-to-read **PNG pages**, **CBZ comic archives**, and **PDF chapter books**.

## Bubble & SFX Types
- `speech`: Classic vertical manga oval with smooth tapered tail (`"tail": [x, y]`).
- `shout`: Jagged impact starburst bubble for shouts & combat.
- `whisper`: Soft dashed-border oval for murmurs.
- `narration`: Crisp white rectangular box with ink border (Register A).
- `cosmic_narration`: Stark pitch-black box with white text (Register B / Seeding Night / Hobbs).
- `sfx`: Angled bold high-contrast sound effect with crisp white/black outer halo.

## Quick Commands
```bash
# Run 1-page Nemu smoke test (generates PNG, CBZ, and PDF)
python3 tools/manga-typesetter/typeset.py demo --out /tmp/manga_demo

# Build a real chapter from its JSON spec
python3 tools/manga-typesetter/typeset.py build "Manga/Book 01/Chapter 01/lettering.json" --out "Manga/Book 01/Chapter 01/build"
```
