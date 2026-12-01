#!/usr/bin/env python3
"""Splash 800x600 do menu GRUB, no formato que o live-build usa."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

ROOT = Path(__file__).resolve().parent
FONTS = Path("/home/herculano/chelbOS/.scratch/x-inter/usr/share/fonts/opentype/inter")
W, H = 800, 600


def font(weight: str, size: int):
    for p in (FONTS / f"Inter-{weight}.otf", Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")):
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def main() -> None:
    bg = Image.open(ROOT / "ready" / "grub-background.png").convert("RGB")
    # cobrir 800x600
    ar = W / H
    iw, ih = bg.size
    if iw / ih > ar:
        nw = int(ih * ar)
        bg = bg.crop(((iw - nw) // 2, 0, (iw + nw) // 2, ih))
    else:
        nh = int(iw / ar)
        bg = bg.crop((0, (ih - nh) // 2, iw, (ih + nh) // 2))
    bg = bg.resize((W, H), Image.LANCZOS)
    bg = ImageEnhance.Brightness(bg).enhance(0.55)

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for y in range(H):
        # topo mais escuro para o logótipo, base escura para o menu
        alpha = int(70 + 150 * max(0.0, (y - H * 0.45) / (H * 0.55)))
        od.line([(0, y), (W, y)], fill=(6, 9, 16, alpha))
    bg = Image.alpha_composite(bg.convert("RGBA"), overlay)

    logo = Image.open(ROOT / "png" / "xhelbos-symbol.png").convert("RGBA")
    logo.thumbnail((120, 120))
    bg.alpha_composite(logo, ((W - logo.width) // 2, 30))

    d = ImageDraw.Draw(bg)
    title = "XhelbOS 12.26 «Silves»"
    f1 = font("SemiBold", 30)
    bbox = d.textbbox((0, 0), title, font=f1)
    d.text(((W - (bbox[2] - bbox[0])) / 2, 165), title, font=f1, fill=(242, 237, 228))

    sub = "Feito no Algarve"
    f2 = font("Regular", 16)
    bbox = d.textbbox((0, 0), sub, font=f2)
    d.text(((W - (bbox[2] - bbox[0])) / 2, 205), sub, font=f2, fill=(232, 176, 75))

    bg.convert("RGB").save(ROOT / "ready" / "grub-splash.png", "PNG", optimize=True)
    print("splash GRUB gerado")


if __name__ == "__main__":
    main()
