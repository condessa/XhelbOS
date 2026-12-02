#!/usr/bin/env python3
"""Gera os diapositivos do instalador: texto à esquerda, foto à direita."""

from pathlib import Path
import textwrap

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "ready" / "calamares"
FONTS = Path("/home/herculano/chelbOS/.scratch/x-inter/usr/share/fonts/opentype/inter")
SPLASH = ROOT.parent / "imagens_splash"

W, H = 560, 315
PANEL = 220
TEXTO = (242, 237, 228)
AREIA = (196, 190, 180)
OURO = (232, 176, 75)
TERRACOTA = (196, 85, 45)
AZUL = (46, 111, 149)

SLIDES = [
    ("images_1.jpeg", "Já incluído",
     "Navegador Firefox, LibreOffice, correio, multimédia, leitor de PDF e loja de aplicações.",
     TERRACOTA),
    ("images_4.jpeg", "Pronto a usar",
     "Wi-Fi e Bluetooth, impressoras e digitalizadores de rede, atualizações de segurança.",
     AZUL),
    ("images_9.jpeg", "Instala se precisares",
     "Flathub, drivers NVIDIA e Broadcom, jogos e ferramentas extra — pela loja, sem terminal.",
     OURO),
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


def make(src: Path, title: str, body: str, tint, path: Path) -> None:
    photo_w = W - PANEL
    canvas = Image.new("RGB", (W, H), (9, 12, 19))

    photo = Image.open(src).convert("RGB")
    photo = cover(photo, (photo_w, H), (0.5, 0.45))
    photo = ImageEnhance.Brightness(photo).enhance(0.92)
    photo = photo.filter(ImageFilter.GaussianBlur(0.3))
    canvas.paste(photo, (PANEL, 0))

    d = ImageDraw.Draw(canvas)
    d.rectangle([0, 0, PANEL, H], fill=(11, 15, 23))
    d.rectangle([PANEL - 4, 0, PANEL, H], fill=tint)

    logo = Image.open(ROOT / "png" / "xhelbos-symbol.png").convert("RGBA")
    logo.thumbnail((30, 30))
    canvas.paste(logo, (24, 24), logo)
    d.text((60, 30), "XhelbOS", font=font("SemiBold", 13), fill=TEXTO)

    d.text((24, 76), title, font=font("SemiBold", 18), fill=TEXTO)

    y = 112
    for line in textwrap.wrap(body, width=27):
        d.text((24, y), line, font=font("Regular", 11), fill=AREIA)
        y += 16

    d.text((24, H - 26), "XhelbOS 12.26 · HCsoftware", font=font("Regular", 8), fill=(150, 154, 166))
    canvas.save(path, "PNG", optimize=True)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for i, (name, title, body, tint) in enumerate(SLIDES, start=1):
        src = SPLASH / name
        if not src.exists():
            raise SystemExit(f"falta {src}")
        make(src, title, body, tint, OUT / f"slide{i}.png")
    print(f"{len(SLIDES)} diapositivos gerados em {OUT}")


if __name__ == "__main__":
    main()
