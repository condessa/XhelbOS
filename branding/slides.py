#!/usr/bin/env python3
"""Gera os diapositivos do instalador a partir de imagens_splash/."""

from pathlib import Path
import textwrap

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "ready" / "calamares"
FONTS = Path("/home/herculano/chelbOS/.scratch/x-inter/usr/share/fonts/opentype/inter")
SPLASH = ROOT.parent / "imagens_splash"

TEXTO = (242, 237, 228)
AREIA = (232, 199, 154)
OURO = (232, 176, 75)
TERRACOTA = (196, 85, 45)
AZUL = (46, 111, 149)

SLIDES = [
    ("images_1.jpeg", "Já incluído",
     ["Navegador, escritório, correio,", "multimédia, PDF e loja de aplicações."], TERRACOTA),
    ("images_4.jpeg", "Pronto a usar",
     ["Wi-Fi e Bluetooth, impressoras e", "digitalizadores de rede, atualizações."], AZUL),
    ("images_9.jpeg", "Instala se precisares",
     ["Flathub, drivers NVIDIA/Broadcom,", "jogos e ferramentas extra — sem terminal."], OURO),
]


def font(weight: str, size: int) -> ImageFont.FreeTypeFont:
    for path in (FONTS / f"Inter-{weight}.otf", Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")):
        if path.exists():
            return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


def cover(im: Image.Image, size: tuple[int, int], focus=(0.5, 0.5)) -> Image.Image:
    tw, th = size
    ar = tw / th
    iw, ih = im.size
    if iw / ih > ar:
        nw = int(ih * ar)
        x = int((iw - nw) * focus[0])
        box = (x, 0, x + nw, ih)
    else:
        nh = int(iw / ar)
        y = int((ih - nh) * focus[1])
        box = (0, y, iw, y + nh)
    return im.crop(box).resize(size, Image.LANCZOS)


def make(src: Path, title: str, lines: list[str], tint, path: Path) -> None:
    w, h = 480, 270
    photo = Image.open(src).convert("RGB")
    photo = cover(photo, (w, h), (0.5, 0.45))
    photo = ImageEnhance.Brightness(photo).enhance(0.62)
    photo = photo.filter(ImageFilter.GaussianBlur(0.6))

    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for x in range(w):
        alpha = int(235 * (1 - min(1.0, x / (w * 0.78))) ** 1.2)
        od.line([(x, 0), (x, h)], fill=(8, 11, 20, alpha))
    photo = Image.alpha_composite(photo.convert("RGBA"), overlay)

    d = ImageDraw.Draw(photo)
    d.rectangle([0, 0, 6, h], fill=tint)
    d.text((22, 58), title, font=font("SemiBold", 21), fill=TEXTO)
    y = 96
    for line in lines:
        d.text((22, y), line, font=font("Regular", 12), fill=AREIA)
        y += 19
    d.text((22, h - 28), "XhelbOS 12.26 · Debian 13", font=font("Regular", 9), fill=(200, 200, 210))
    photo.convert("RGB").save(path, "PNG", optimize=True)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for i, (name, title, lines, tint) in enumerate(SLIDES, start=1):
        src = SPLASH / name
        if not src.exists():
            raise SystemExit(f"falta {src}")
        make(src, title, lines, tint, OUT / f"slide{i}.png")
    print(f"{len(SLIDES)} diapositivos gerados em {OUT}")


if __name__ == "__main__":
    main()
