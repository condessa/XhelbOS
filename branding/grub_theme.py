#!/usr/bin/env python3
"""Gera as imagens 9-slice de seleção do tema GRUB do ChelbOS."""

from pathlib import Path

from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent / "ready" / "grub"
SIZE = 64
RADIUS = 12
FILL = (46, 111, 149, 150)
BORDER = (232, 176, 75, 235)


def plate() -> Image.Image:
    im = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((1, 1, SIZE - 2, SIZE - 2), radius=RADIUS, fill=FILL,
                        outline=BORDER, width=2)
    return im


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    im = plate()
    m = 18
    pieces = {
        "select_nw.png": (0, 0, m, m),
        "select_n.png": (m, 0, SIZE - m, m),
        "select_ne.png": (SIZE - m, 0, SIZE, m),
        "select_w.png": (0, m, m, SIZE - m),
        "select_c.png": (m, m, SIZE - m, SIZE - m),
        "select_e.png": (SIZE - m, m, SIZE, SIZE - m),
        "select_sw.png": (0, SIZE - m, m, SIZE),
        "select_s.png": (m, SIZE - m, SIZE - m, SIZE),
        "select_se.png": (SIZE - m, SIZE - m, SIZE, SIZE),
    }
    for name, box in pieces.items():
        im.crop(box).save(OUT / name, "PNG", optimize=True)
    print(f"9-slice gerado em {OUT}")


if __name__ == "__main__":
    main()
