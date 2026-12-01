#!/usr/bin/env python3
"""Splash 800x600 do GRUB no layout do live-build, com identidade XhelbOS."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
FONTS = Path("/home/herculano/chelbOS/.scratch/x-inter/usr/share/fonts/opentype/inter")
W, H = 800, 600


def font(weight: str, size: int):
    for p in (FONTS / f"Inter-{weight}.otf", Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")):
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def main() -> None:
    bg = Image.new("RGB", (W, H), (5, 7, 15))
    logo = Image.open(ROOT / "png" / "xhelbos-symbol.png").convert("RGBA")
    logo.thumbnail((150, 150))
    bg.paste(logo, (40, 48), logo)

    d = ImageDraw.Draw(bg)
    x = 235
    d.text((x, 45), "XhelbOS 12.26 (Silves)", font=font("SemiBold", 28), fill=(242, 237, 228))
    d.text((x, 82), "amd64", font=font("SemiBold", 28), fill=(242, 237, 228))
    d.text((x, 138), "Desktop · Cinnamon 6.4", font=font("SemiBold", 18), fill=(232, 176, 75))
    d.text((x, 166), "Base estável · feito no Algarve", font=font("Regular", 13), fill=(200, 203, 214))
    d.text((x, 188), "xhelbos.org", font=font("Regular", 13), fill=(140, 146, 163))

    bg.save(ROOT / "ready" / "grub-splash.png", "PNG", optimize=True)
    print("splash GRUB gerado")


if __name__ == "__main__":
    main()
