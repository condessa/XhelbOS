#!/usr/bin/env python3
"""
Deriva a arte fotográfica do XhelbOS a partir da fotografia do Castelo de
Silves fornecida pelo projeto.

As imagens finais são pré-renderizadas para branding/ready/ e versionadas no
repositório, para que a construção da ISO não dependa de Python/Pillow.

Uso: python3 branding/photo.py
"""

from __future__ import annotations

from pathlib import Path
import textwrap

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "source" / "castelo_silves.jpeg"
READY = ROOT / "ready"
FONTS = Path("/home/herculano/chelbOS/.scratch/x-inter/usr/share/fonts/opentype/inter")

NOITE = (10, 14, 24)
TEXTO = (242, 237, 228)
AREIA = (232, 199, 154)
OURO = (232, 176, 75)
TERRACOTA = (196, 85, 45)


def font(weight: str, size: int) -> ImageFont.FreeTypeFont:
    candidates = [FONTS / f"Inter-{weight}.otf", Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")]
    for path in candidates:
        if path.exists():
            return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


def cover(im: Image.Image, size: tuple[int, int], focus: tuple[float, float] = (0.5, 0.5)) -> Image.Image:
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


def vgrad(size: tuple[int, int], stops: list[tuple[float, tuple[int, int, int, int]]]) -> Image.Image:
    """Gradiente vertical; stops = [(posição 0..1, (r,g,b,a))]."""
    w, h = size
    pos = np.array([s[0] for s in stops])
    cols = np.array([s[1] for s in stops], dtype=np.float32)
    xs = np.linspace(0, 1, h)
    grad = np.stack([np.interp(xs, pos, cols[:, c]) for c in range(4)], axis=1)
    grad = np.repeat(grad[:, None, :], w, axis=1).astype(np.uint8)
    return Image.fromarray(grad, "RGBA")


def hgrad(size: tuple[int, int], stops: list[tuple[float, tuple[int, int, int, int]]]) -> Image.Image:
    w, h = size
    pos = np.array([s[0] for s in stops])
    cols = np.array([s[1] for s in stops], dtype=np.float32)
    xs = np.linspace(0, 1, w)
    grad = np.stack([np.interp(xs, pos, cols[:, c]) for c in range(4)], axis=1)
    grad = np.repeat(grad[None, :, :], h, axis=0).astype(np.uint8)
    return Image.fromarray(grad, "RGBA")


def radial(size: tuple[int, int], center: tuple[float, float], radius: float,
           color: tuple[int, int, int], alpha: float) -> Image.Image:
    w, h = size
    yy, xx = np.mgrid[0:h, 0:w]
    cx, cy = center[0] * w, center[1] * h
    d = np.sqrt(((xx - cx) / (radius * w)) ** 2 + ((yy - cy) / (radius * w)) ** 2)
    a = np.clip(1 - d, 0, 1) ** 2 * alpha * 255
    arr = np.zeros((h, w, 4), dtype=np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = color
    arr[..., 3] = a.astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


def vignette(size: tuple[int, int], strength: float) -> Image.Image:
    w, h = size
    yy, xx = np.mgrid[0:h, 0:w]
    cx, cy = w / 2, h / 2
    d = np.sqrt(((xx - cx) / (0.75 * w)) ** 2 + ((yy - cy) / (0.75 * h)) ** 2)
    a = np.clip((d - 0.55) / 0.65, 0, 1) ** 1.6 * strength * 255
    arr = np.zeros((h, w, 4), dtype=np.uint8)
    arr[..., 3] = a.astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


def grain(im: Image.Image, amount: float = 3.5) -> Image.Image:
    arr = np.asarray(im).astype(np.int16)
    noise = np.random.default_rng(7).normal(0, amount, arr.shape[:2])[..., None]
    arr = np.clip(arr + noise, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, "RGB")


def grade(im: Image.Image, *, warm: bool = True) -> Image.Image:
    im = im.filter(ImageFilter.GaussianBlur(1.1))
    im = ImageEnhance.Color(im).enhance(1.10)
    im = ImageEnhance.Contrast(im).enhance(1.07)
    arr = np.asarray(im).astype(np.float32)
    lum = arr.mean(axis=2) / 255.0
    if warm:
        arr[..., 0] += (lum ** 1.5) * 12          # altas luzes mais quentes
        arr[..., 2] += (1 - lum) * 16             # sombras mais frias
    else:
        arr[..., 0] += 10
        arr[..., 2] += 4
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")


def base_photo(size: tuple[int, int], focus=(0.5, 0.52)) -> Image.Image:
    src = Image.open(SRC).convert("RGB")
    return cover(src, size, focus)


def wallpaper(path: Path, size: tuple[int, int], *, light: bool) -> None:
    w, h = size
    im = grade(base_photo(size))
    if light:
        im = ImageEnhance.Brightness(im).enhance(1.04)
        top = vgrad(size, [(0.0, (12, 18, 34, 40)), (0.45, (12, 18, 34, 0)), (1.0, (8, 10, 18, 0))])
        bottom = vgrad(size, [(0.55, (6, 8, 14, 0)), (1.0, (6, 8, 14, 150))])
        vig = vignette(size, 0.18)
    else:
        im = ImageEnhance.Brightness(im).enhance(0.86)
        top = vgrad(size, [(0.0, (5, 8, 18, 165)), (0.52, (6, 9, 20, 0)), (1.0, (4, 5, 10, 0))])
        bottom = vgrad(size, [(0.5, (4, 6, 12, 0)), (1.0, (3, 4, 9, 205))])
        vig = vignette(size, 0.42)
    im = Image.alpha_composite(im.convert("RGBA"), radial(size, (0.56, 0.66), 0.55, TERRACOTA, 0.16 if not light else 0.10))
    im = Image.alpha_composite(im, top)
    im = Image.alpha_composite(im, bottom)
    im = Image.alpha_composite(im, vig)
    rgb = grain(im.convert("RGB"))
    rgb.save(path, "JPEG", quality=92, optimize=True, progressive=True)


def lightdm(path: Path, size: tuple[int, int]) -> None:
    im = grade(base_photo(size, (0.5, 0.5)))
    im = ImageEnhance.Brightness(im).enhance(0.8)
    shade = hgrad(size, [(0.0, (6, 8, 16, 225)), (0.42, (6, 8, 16, 120)), (0.75, (6, 8, 16, 20)), (1.0, (6, 8, 16, 90))])
    im = Image.alpha_composite(im.convert("RGBA"), shade)
    im = Image.alpha_composite(im, vgrad(size, [(0.0, (4, 6, 12, 80)), (1.0, (4, 6, 12, 180))]))
    im = Image.alpha_composite(im, vignette(size, 0.35))
    grain(im.convert("RGB")).save(path, "JPEG", quality=92, optimize=True)


def dark_backdrop(path: Path, size: tuple[int, int], *, blur: float, dark: float) -> None:
    im = grade(base_photo(size))
    im = im.filter(ImageFilter.GaussianBlur(blur))
    im = ImageEnhance.Brightness(im).enhance(dark)
    im = Image.alpha_composite(im.convert("RGBA"), vgrad(size, [(0.0, (6, 8, 16, 200)), (0.6, (6, 8, 16, 120)), (1.0, (3, 4, 9, 235))]))
    im = Image.alpha_composite(im, radial(size, (0.62, 0.55), 0.5, TERRACOTA, 0.18))
    im = Image.alpha_composite(im, vignette(size, 0.55))
    grain(im.convert("RGB")).save(path, "PNG", optimize=True)


def logo(size: int) -> Image.Image:
    p = ROOT / "png" / "xhelbos-symbol.png"
    if not p.exists():
        p = ROOT / "svg" / "xhelbos-symbol.svg"
    im = Image.open(p).convert("RGBA")
    return im.resize((size, size), Image.LANCZOS)


def welcome(path: Path, size: tuple[int, int]) -> None:
    w, h = size
    canvas = Image.new("RGB", size, NOITE)
    photo = grade(base_photo(size, (0.5, 0.45)))
    photo = ImageEnhance.Brightness(photo).enhance(0.75)
    photo = Image.alpha_composite(photo.convert("RGBA"), vgrad(size, [(0.0, (10, 14, 24, 60)), (1.0, (10, 14, 24, 200))]))
    xs = np.linspace(0, 1, w)
    mask_arr = np.clip((xs - 0.18) / 0.55, 0, 1) ** 0.9 * 255
    mask = Image.fromarray(np.tile(mask_arr, (h, 1)).astype(np.uint8), "L")
    canvas.paste(photo, (0, 0), mask)
    shade = hgrad(size, [(0.0, (10, 14, 24, 255)), (0.5, (10, 14, 24, 235)), (0.72, (10, 14, 24, 90)), (1.0, (10, 14, 24, 0))])
    canvas = Image.alpha_composite(canvas.convert("RGBA"), shade)

    d = ImageDraw.Draw(canvas)
    d.rectangle([0, 0, w, 6], fill=TERRACOTA)
    sym = logo(int(h * 0.30))
    canvas.alpha_composite(sym, (int(w * 0.07), int(h * 0.14)))
    x = int(w * 0.07) + sym.width + int(w * 0.03)
    f1 = font("SemiBold", int(h * 0.115))
    f2 = font("Regular", int(h * 0.040))
    f3 = font("Regular", int(h * 0.030))
    d.text((x, int(h * 0.16)), "Xhelb", font=f1, fill=TEXTO)
    cw = d.textlength("Xhelb", font=f1)
    d.text((x + cw, int(h * 0.16)), "OS", font=f1, fill=OURO)
    d.text((x, int(h * 0.30)), "12.26 «Silves»", font=f2, fill=AREIA)
    d.text((int(w * 0.07), int(h * 0.58)), "Bem-vindo ao teu novo computador.", font=f2, fill=TEXTO)
    d.text((int(w * 0.07), int(h * 0.66)), "Feito no Algarve. Pronto para o dia a dia.", font=f3, fill=AREIA)
    canvas.convert("RGB").save(path, "PNG", optimize=True)


def slide(path: Path, size: tuple[int, int], title: str, subtitle: str,
          focus: tuple[float, float], tint: tuple[int, int, int]) -> None:
    w, h = size
    photo = grade(base_photo(size, focus))
    photo = ImageEnhance.Brightness(photo).enhance(0.72)
    canvas = Image.alpha_composite(photo.convert("RGBA"), hgrad(size, [(0.0, (8, 11, 20, 245)), (0.55, (8, 11, 20, 190)), (1.0, (8, 11, 20, 40))]))
    canvas = Image.alpha_composite(canvas, radial(size, (0.85, 0.2), 0.45, tint, 0.22))
    d = ImageDraw.Draw(canvas)
    d.rectangle([0, 0, max(6, w // 60), h], fill=tint)

    title_font = font("SemiBold", max(16, int(h * 0.075)))
    body_font = font("Regular", max(10, int(h * 0.040)))
    d.text((int(w * 0.06), int(h * 0.50)), title, font=title_font, fill=TEXTO)

    body_width = int((w * 0.88) / (body_font.size * 0.52))
    y = int(h * 0.64)
    for line in textwrap.wrap(subtitle, width=max(20, body_width))[:3]:
        d.text((int(w * 0.06), y), line, font=body_font, fill=AREIA)
        y += int(h * 0.075)

    canvas.convert("RGB").save(path, "PNG", optimize=True)


def main() -> None:
    READY.mkdir(parents=True, exist_ok=True)
    (READY / "wallpaper").mkdir(exist_ok=True)

    wallpaper(READY / "wallpaper" / "xhelbos-silves-noite.jpg", (2560, 1440), light=False)
    wallpaper(READY / "wallpaper" / "xhelbos-silves-amanhecer.jpg", (2560, 1440), light=True)
    lightdm(READY / "lightdm.jpg", (1920, 1080))
    dark_backdrop(READY / "grub-background.png", (1920, 1080), blur=7.0, dark=0.55)
    dark_backdrop(READY / "plymouth-background.png", (1920, 1080), blur=11.0, dark=0.45)

    brand = READY / "calamares"
    brand.mkdir(exist_ok=True)
    welcome(brand / "welcome.png", (900, 520))
    # diapositivos gerados por branding/slides.py
    # slide(brand / "slide1.png", (480, 270), "Tudo no seu lugar",
          "A barra em baixo, o menu ao centro, os programas onde esperas.",
          (0.5, 0.45), TERRACOTA)
    # diapositivos gerados por branding/slides.py
    # slide(brand / "slide2.png", (480, 270), "Já trazes o essencial",
          "Navegador, escritório, correio e multimédia — prontos a usar.",
          (0.4, 0.6), (46, 111, 149))
    # diapositivos gerados por branding/slides.py
    # slide(brand / "slide3.png", (480, 270), "Feito para durar",
          "Base Debian 13, atualizações de segurança, sem terminal obrigatório.",
          (0.6, 0.4), OURO)

    print("Imagens fotográficas geradas em", READY)


if __name__ == "__main__":
    main()
