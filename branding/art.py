#!/usr/bin/env python3
"""
Arte original do ChelbOS — Castelo de Silves estilizado.

Gera os SVGs em branding/svg/. A conversão para PNG é feita por
scripts/render-assets.sh (rsvg-convert), com a fonte Inter.

Uso: python3 branding/art.py
"""

from __future__ import annotations

import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SVG_DIR = ROOT / "svg"

# Paleta ChelbOS
NOITE = "#141B2B"
NOITE_FUNDA = "#0C111C"
PEDRA = "#D9A066"
AREIA = "#E8C79A"
TERRACOTA = "#C4552D"
TERRACOTA_FUNDA = "#9C3F1F"
OURO = "#E8B04B"
ATLANTICO = "#2E6F95"
TEXTO = "#F2EDE4"

CASTELO = {
    "claro": "#E7BC8B",
    "medio": "#CE9159",
    "escuro": "#A9653A",
    "sombra": "#7A4526",
    "vinco": "#6B3A20",
}

W, H = 3840, 2160          # wallpaper
HORIZON = 1400


def _r(v: float) -> str:
    return f"{v:.1f}"


def merlons(x0: float, x1: float, y: float, mw: float = 16, gap: float = 10,
            h: float = 14) -> list[str]:
    total = x1 - x0
    step = mw + gap
    n = int((total + gap) // step)
    used = n * step - gap
    start = x0 + (total - used) / 2
    return [
        f'<rect x="{_r(start + i * step)}" y="{_r(y - h)}" width="{_r(mw)}" height="{_r(h)}"/>'
        for i in range(n)
    ]


def window(cx: float, top: float, w: float, h: float) -> str:
    r = w / 2
    d = (f"M {_r(cx - r)} {_r(top + h)} L {_r(cx - r)} {_r(top + r)} "
         f"A {_r(r)} {_r(r)} 0 0 1 {_r(cx + r)} {_r(top + r)} "
         f"L {_r(cx + r)} {_r(top + h)} Z")
    return f'<path d="{d}"/>'


def castle(cx: float, base_y: float, s: float, *, detail: bool = True,
           windows: bool = True, gate: bool = True,
           windows_fill: str = "#0A0E17",
           gate_fill: str = "#0A0E17",
           gate_stroke: str = CASTELO["vinco"]) -> str:
    """Castelo local: base em y=0, largura ~340, luz vinda da esquerda."""
    p: list[str] = [f'<g transform="translate({cx:.2f},{base_y:.2f}) scale({s:.4f})">']

    p.append('<rect x="-170" y="-100" width="340" height="100"/>')
    p.extend(merlons(-170, 170, -100))
    for x0, x1, top in ((-164, -96, -156), (96, 164, -144), (-30, 30, -212)):
        p.append(f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{-top}"/>')
        p.extend(merlons(x0, x1, top, mw=15, gap=9, h=13))

    # Faces direitas mais escuras
    p.append('<g fill="#6B3A20" opacity="0.22">')
    p.append('<rect x="18" y="-212" width="12" height="212"/>')
    p.append('<rect x="-108" y="-156" width="12" height="156"/>')
    p.append('<rect x="152" y="-144" width="12" height="144"/>')
    p.append('<rect x="156" y="-100" width="14" height="100"/>')
    p.append('</g>')

    if detail:
        p.append(f'<g stroke="{CASTELO["vinco"]}" stroke-width="1.6" opacity="0.16">')
        for y in (-84, -66, -48, -30, -14):
            p.append(f'<path d="M -170 {y} L 170 {y}"/>')
        p.append('</g>')

    if gate:
        g = "M -32 0 L -32 -30 A 32 32 0 0 1 32 -30 L 32 0 Z"
        p.append(f'<path d="{g}" fill="{gate_fill}"/>')
        p.append(f'<path d="{g}" fill="none" stroke="{gate_stroke}" '
                 f'stroke-width="2.6" opacity="0.6"/>')
        p.append('<rect x="-38" y="-6" width="76" height="6" fill="#8A4E2B" opacity="0.9"/>')

    if windows:
        p.append(f'<g fill="{windows_fill}" opacity="0.92">')
        p.append(window(-130, -138, 10, 38))
        p.append(window(130, -126, 10, 34))
        p.append(window(-12, -190, 8, 30))
        p.append(window(12, -190, 8, 30))
        p.append('</g>')

    p.append('</g>')
    return "".join(p)


# ---------------------------------------------------------------------------
# Logótipo
# ---------------------------------------------------------------------------

def symbol_svg() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <linearGradient id="noite" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#22304F"/>
      <stop offset="0.55" stop-color="#141B2B"/>
      <stop offset="1" stop-color="#0A0E17"/>
    </linearGradient>
    <radialGradient id="brasa" cx="0.5" cy="0.55" r="0.6">
      <stop offset="0" stop-color="{TERRACOTA}" stop-opacity="0.50"/>
      <stop offset="0.6" stop-color="{TERRACOTA}" stop-opacity="0.10"/>
      <stop offset="1" stop-color="{TERRACOTA}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="sol" cx="0.5" cy="0.42" r="0.58">
      <stop offset="0" stop-color="#FDF0CE"/>
      <stop offset="0.5" stop-color="{OURO}"/>
      <stop offset="1" stop-color="#D9763C"/>
    </radialGradient>
    <radialGradient id="halo" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{OURO}" stop-opacity="0.45"/>
      <stop offset="1" stop-color="{OURO}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="pedra" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{CASTELO['claro']}"/>
      <stop offset="0.55" stop-color="{CASTELO['medio']}"/>
      <stop offset="1" stop-color="{CASTELO['escuro']}"/>
    </linearGradient>
    <linearGradient id="chao" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#101725"/>
      <stop offset="1" stop-color="#070A10"/>
    </linearGradient>
    <clipPath id="recorte"><rect x="16" y="16" width="480" height="480" rx="112"/></clipPath>
  </defs>

  <rect x="16" y="16" width="480" height="480" rx="112" fill="url(#noite)"/>
  <g clip-path="url(#recorte)">
    <rect x="16" y="16" width="480" height="480" fill="url(#brasa)"/>

    <g fill="{AREIA}">
      <circle cx="96" cy="92" r="2.2" opacity="0.55"/>
      <circle cx="150" cy="150" r="1.4" opacity="0.4"/>
      <circle cx="392" cy="104" r="2.6" opacity="0.6"/>
      <circle cx="424" cy="168" r="1.5" opacity="0.35"/>
      <circle cx="330" cy="70" r="1.2" opacity="0.3"/>
      <circle cx="78" cy="190" r="1.3" opacity="0.3"/>
    </g>

    <ellipse cx="256" cy="268" rx="150" ry="150" fill="url(#halo)"/>
    <circle cx="256" cy="238" r="86" fill="url(#sol)" opacity="0.95"/>

    <path d="M 16 424 C 120 396 200 404 256 404 C 330 404 420 392 496 418 L 496 496 L 16 496 Z"
          fill="url(#chao)"/>
    <g fill="url(#pedra)">{castle(256, 404, 1.42)}</g>
    <path d="M 16 452 C 140 430 340 438 496 450 L 496 496 L 16 496 Z"
          fill="#070A10" opacity="0.85"/>
    <ellipse cx="256" cy="452" rx="150" ry="12" fill="{OURO}" opacity="0.08"/>
  </g>

  <rect x="16" y="16" width="480" height="480" rx="112" fill="none"
        stroke="{OURO}" stroke-opacity="0.55" stroke-width="3"/>
  <rect x="24" y="24" width="464" height="464" rx="105" fill="none"
        stroke="{AREIA}" stroke-opacity="0.12" stroke-width="1.5"/>
</svg>
'''


def horizontal_svg() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 200" width="840" height="200">
  <defs>
    <linearGradient id="pedra2" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{CASTELO['claro']}"/>
      <stop offset="0.55" stop-color="{CASTELO['medio']}"/>
      <stop offset="1" stop-color="{CASTELO['escuro']}"/>
    </linearGradient>
    <clipPath id="sym"><rect x="16" y="16" width="480" height="480" rx="112"/></clipPath>
  </defs>
  <g transform="translate(20,20) scale(0.32)">
    <rect x="16" y="16" width="480" height="480" rx="112" fill="{NOITE}"/>
    <g clip-path="url(#sym)">
      <circle cx="256" cy="258" r="88" fill="{OURO}" opacity="0.92"/>
      <g fill="url(#pedra2)">{castle(256, 404, 1.42, detail=False)}</g>
    </g>
    <rect x="16" y="16" width="480" height="480" rx="112" fill="none"
          stroke="{OURO}" stroke-opacity="0.45" stroke-width="4"/>
  </g>
  <text x="204" y="124" font-family="Inter" font-size="76" font-weight="600"
        fill="{TEXTO}" letter-spacing="-1">Chelb<tspan font-weight="300"
        fill="{OURO}">OS</tspan></text>
  <text x="206" y="158" font-family="Inter" font-size="18" font-weight="400"
        fill="{AREIA}" opacity="0.78" letter-spacing="2.4">FEITO NO ALGARVE</text>
</svg>
'''


def symbolic_svg() -> str:
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24">
  <path fill="#ffffff" d="M2 21V10h2V7.5h2.4V10h2.2V7.5h2.3V10h2.2V4.5h2.3V10h2.2V7.5H20V10h2v11h-7.2v-4.6a2.8 2.8 0 0 0-5.6 0V21Zm2.2-6.5h2.6V12H4.2Zm4.8 0h2.6V12H9Zm4.8 0h2.6V12h-2.6Zm4.8 0h2.6V12h-2.6Z"/>
</svg>
'''


# ---------------------------------------------------------------------------
# Wallpapers
# ---------------------------------------------------------------------------

def _stars(count: int, max_y: int, sun: tuple[float, float], seed: int) -> str:
    rnd = random.Random(seed)
    out = []
    for _ in range(count):
        x = rnd.uniform(60, W - 60)
        y = rnd.uniform(40, max_y)
        if (x - sun[0]) ** 2 + (y - sun[1]) ** 2 < 520 ** 2:
            continue
        r = rnd.choice([1.0, 1.2, 1.6, 2.2, 2.8])
        o = rnd.uniform(0.15, 0.85)
        out.append(f'<circle cx="{_r(x)}" cy="{_r(y)}" r="{_r(r)}" opacity="{o:.2f}"/>')
    return "".join(out)


def _hill_path(y_base: float, points: list[tuple[float, float]]) -> str:
    d = f"M {-40} {H} L {-40} {_r(y_base)}"
    prev_x, prev_y = -40, y_base
    for x, y in points:
        cx = (prev_x + x) / 2
        d += f" Q {_r(cx)} {_r(prev_y)} {_r(x)} {_r(y)}"
        prev_x, prev_y = x, y
    d += f" L {W + 40} {_r(prev_y)} L {W + 40} {H} Z"
    return d


def _bridge(x0: float, x1: float, deck: float, water: float, color: str) -> str:
    """Ponte velha de Silves: tabuleiro com cinco arcos de volta perfeita."""
    r = 80.0
    base = deck + 118
    n = 5
    span = x1 - x0
    pitch = span / n
    d = f"M {_r(x0)} {_r(deck)} L {_r(x1)} {_r(deck)} L {_r(x1)} {_r(base)} L {_r(x0)} {_r(base)} Z "
    for i in range(n):
        cx = x0 + pitch * (i + 0.5)
        spring = base - 6
        d += (f"M {_r(cx - r)} {_r(base + 4)} L {_r(cx - r)} {_r(spring)} "
              f"A {_r(r)} {_r(r)} 0 0 1 {_r(cx + r)} {_r(spring)} "
              f"L {_r(cx + r)} {_r(base + 4)} Z ")
    out = [f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>']
    out.append(f'<rect x="{_r(x0 - 14)}" y="{_r(deck - 14)}" width="{_r(span + 28)}" height="14" fill="{color}"/>')
    out.append(f'<g fill="{color}" opacity="0.8">')
    for i in range(22):
        out.append(f'<rect x="{_r(x0 - 10 + i * (span + 20) / 22)}" y="{_r(deck - 26)}" width="8" height="12"/>')
    out.append('</g>')
    return "".join(out)


def _tree(x: float, base: float, s: float, color: str) -> str:
    return (f'<g transform="translate({x},{base}) scale({s})" fill="{color}">'
            f'<rect x="-10" y="-170" width="20" height="170" rx="7"/>'
            f'<ellipse cx="0" cy="-215" rx="120" ry="72"/>'
            f'<ellipse cx="-74" cy="-185" rx="80" ry="50"/>'
            f'<ellipse cx="76" cy="-188" rx="86" ry="48"/>'
            f'<ellipse cx="6" cy="-248" rx="76" ry="46"/>'
            f'</g>')


def _village(light: bool) -> str:
    if light:
        return ""
    rnd = random.Random(11)
    out = ['<g>']
    for _ in range(14):
        x = rnd.uniform(340, 1500)
        y = rnd.uniform(1318, 1352)
        out.append(f'<rect x="{_r(x)}" y="{_r(y)}" width="5" height="4" rx="1" fill="{OURO}" opacity="0.75"/>')
        out.append(f'<rect x="{_r(x + 1)}" y="{_r(y + 40)}" width="3" height="16" fill="{OURO}" opacity="0.10"/>')
    out.append('</g>')
    return "".join(out)


def wallpaper_svg(light: bool = False) -> str:
    sun = (980.0, 1215.0)
    horizon = 1360.0
    water_bottom = 1730.0

    if light:
        sky_stops = [
            (0.00, "#FFF6E8"), (0.26, "#FBE6C8"), (0.46, "#F6D2A8"),
            (0.60, "#EFB583"), (0.68, "#E9A071"), (0.72, "#E28F60"),
            (1.00, "#E28F60"),
        ]
        sun_fill, halo = "#FFFDF4", "#FFE7B8"
        far_hill, near_hill = "#DDAE8E", "#C99271"
        castle_fill, castle_rim = "#B5663C", "#C97A4C"
        window_fill = "#5B3220"
        bridge_col, river_top, river_bottom = "#A9714B", "#B9D0D6", "#8FA9B4"
        refl, tree = "#FBE7C2", "#4F5B45"
        margem_top, margem_bottom = "#5E6B50", "#3C4632"
        agua_fundo = "#6F8B97"
        stars = ""
        cloud_op = 0.5
    else:
        sky_stops = [
            (0.00, "#05070F"), (0.24, "#0B1226"), (0.44, "#1B2038"),
            (0.58, "#3A2436"), (0.66, "#7A3427"), (0.72, "#BC5C33"),
            (0.78, "#EB9552"), (0.84, "#F7C98F"), (1.00, "#F7C98F"),
        ]
        sun_fill, halo = "#FFE9B8", "#F6C173"
        far_hill, near_hill = "#171A2B", "#0F1220"
        castle_fill, castle_rim = "#0B0910", "#5A3324"
        window_fill = "#F2B45C"
        bridge_col, river_top, river_bottom = "#141320", "#231B26", "#0B0C13"
        refl, tree = "#F6C173", "#070A0F"
        margem_top, margem_bottom = "#171320", "#05060A"
        agua_fundo = "#07080E"
        stars = f'<g fill="{AREIA}" opacity="0.9">{_stars(160, 1160, sun, 7)}</g>'
        cloud_op = 0.10

    stops = "".join(f'<stop offset="{o:.2f}" stop-color="{c}"/>' for o, c in sky_stops)

    ripple = f'<g stroke="{refl}" stroke-linecap="round">'
    rnd = random.Random(21)
    for _ in range(34):
        x = rnd.uniform(60, W - 60)
        y = rnd.uniform(horizon + 30, water_bottom - 30)
        w = rnd.uniform(40, 240)
        o = rnd.uniform(0.05, 0.22) * (0.6 if light else 1.0)
        ripple += (f'<path d="M {_r(x)} {_r(y)} H {_r(x + w)}" '
                   f'stroke-width="{rnd.choice([3, 4, 6])}" opacity="{o:.2f}"/>')
    ripple += '</g>'

    # coluna de reflexo do sol, suave, sem retângulos
    refl_col = (
        f'<g>'
        f'<ellipse cx="{sun[0]}" cy="{horizon + 30}" rx="380" ry="70" fill="url(#brilho)"/>'
        f'<ellipse cx="{sun[0]}" cy="{horizon + 130}" rx="290" ry="60" fill="url(#brilho)" opacity="0.8"/>'
        f'<ellipse cx="{sun[0]}" cy="{horizon + 240}" rx="200" ry="46" fill="url(#brilho)" opacity="0.55"/>'
        f'</g>'
    )

    birds = (f'<g stroke="{TEXTO if not light else "#7A4A33"}" stroke-width="4" '
             f'fill="none" stroke-linecap="round" opacity="{0.5 if not light else 0.6}">'
             f'<path d="M 1620 780 q 18 -16 36 0 q 18 -16 36 0"/>'
             f'<path d="M 1730 860 q 12 -11 24 0 q 12 -11 24 0"/>'
             f'<path d="M 1540 900 q 9 -8 18 0 q 9 -8 18 0"/>'
             f'</g>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
  <defs>
    <linearGradient id="ceu" x1="0" y1="0" x2="0" y2="1">{stops}</linearGradient>
    <radialGradient id="halo" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{halo}" stop-opacity="{0.6 if light else 0.5}"/>
      <stop offset="0.42" stop-color="{halo}" stop-opacity="0.2"/>
      <stop offset="1" stop-color="{halo}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="sol" cx="0.5" cy="0.4" r="0.62">
      <stop offset="0" stop-color="{sun_fill}"/>
      <stop offset="0.6" stop-color="{halo}"/>
      <stop offset="1" stop-color="{halo}"/>
    </radialGradient>
    <linearGradient id="rio" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{river_top}"/>
      <stop offset="0.55" stop-color="{river_bottom}"/>
      <stop offset="1" stop-color="{agua_fundo}"/>
    </linearGradient>
    <linearGradient id="margem" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{margem_top}"/>
      <stop offset="1" stop-color="{margem_bottom}"/>
    </linearGradient>
    <radialGradient id="vinheta" cx="0.5" cy="0.42" r="0.8">
      <stop offset="0.5" stop-color="#000000" stop-opacity="0"/>
      <stop offset="1" stop-color="#000000" stop-opacity="{0.25 if light else 0.55}"/>
    </radialGradient>
    <radialGradient id="brilho" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{refl}" stop-opacity="{0.5 if light else 0.4}"/>
      <stop offset="0.6" stop-color="{refl}" stop-opacity="{0.16 if light else 0.12}"/>
      <stop offset="1" stop-color="{refl}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="nevoa" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{refl}" stop-opacity="{0.5 if light else 0.32}"/>
      <stop offset="1" stop-color="{refl}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="agua"><rect x="0" y="{horizon}" width="{W}" height="{H - horizon}"/></clipPath>
  </defs>

  <rect width="{W}" height="{horizon + 2}" fill="url(#ceu)"/>
  {stars}
  <ellipse cx="{sun[0]}" cy="{sun[1]}" rx="620" ry="540" fill="url(#halo)"/>

  <g fill="{refl}" opacity="{cloud_op}">
    <ellipse cx="760" cy="1120" rx="560" ry="34"/>
    <ellipse cx="1980" cy="1060" rx="640" ry="30"/>
    <ellipse cx="2600" cy="1180" rx="520" ry="26"/>
    <ellipse cx="1420" cy="1240" rx="700" ry="28"/>
    <ellipse cx="3300" cy="1100" rx="380" ry="22"/>
  </g>

  <circle cx="{sun[0]}" cy="{sun[1]}" r="{150 if light else 165}" fill="url(#sol)" opacity="{0.98 if light else 0.96}"/>
  {birds}

  <path d="{_hill_path(horizon, [(0, horizon), (520, 1318), (1100, 1352), (1750, 1330), (2400, 1352), (3100, 1310), (3840, horizon)])}" fill="{far_hill}"/>
  <path d="{_hill_path(horizon, [(0, 1352), (420, 1338), (980, 1358), (1600, 1344), (2300, 1356), (2960, 1338), (3840, 1352)])}" fill="{near_hill}"/>

  <!-- rio -->
  <rect x="0" y="{horizon}" width="{W}" height="{H - horizon}" fill="url(#rio)"/>
  <g clip-path="url(#agua)">
    {refl_col}
    {ripple}

    <!-- névoa do horizonte -->
    <rect x="0" y="{horizon - 10}" width="{W}" height="120" fill="url(#nevoa)"/>
    {_village(light)}
  </g>

  <!-- colina e castelo -->
  <path d="M 2050 {horizon} C 2180 1320 2380 1266 2600 1262 C 2850 1258 3120 1284 3320 1318 C 3480 1344 3600 1372 3700 {horizon} Z"
        fill="{near_hill}"/>
  <g fill="{castle_rim}" opacity="0.8">{castle(2846, 1342, 2.15, detail=False, gate=False)}</g>
  <g fill="{castle_fill}">{castle(2854, 1352, 2.15, detail=False, windows_fill="{window_fill}",
        gate_fill="#05070C" if not light else "#4A2818",
        gate_stroke="#05070C" if not light else "#6B3A20")}</g>

  <rect width="{W}" height="{H}" fill="url(#vinheta)"/>
</svg>
'''


# ---------------------------------------------------------------------------
# Peças de marca
# ---------------------------------------------------------------------------

def dim_bg_svg(w: int = 1920, h: int = 1080, *, plymouth: bool = False) -> str:
    """Fundo escuro e sóbrio para GRUB e Plymouth."""
    cx = w * 0.78
    base = h * 0.86
    s = (h / 1080) * 0.9
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <defs>
    <linearGradient id="fundo" x1="0" y1="0" x2="0.2" y2="1">
      <stop offset="0" stop-color="#0B1020"/>
      <stop offset="0.6" stop-color="#0A0E17"/>
      <stop offset="1" stop-color="#05060A"/>
    </linearGradient>
    <radialGradient id="brasa" cx="0.72" cy="0.8" r="0.55">
      <stop offset="0" stop-color="{TERRACOTA}" stop-opacity="0.30"/>
      <stop offset="0.55" stop-color="{TERRACOTA}" stop-opacity="0.08"/>
      <stop offset="1" stop-color="{TERRACOTA}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="pedra3" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#4A2C20"/>
      <stop offset="1" stop-color="#1A1116"/>
    </linearGradient>
    <radialGradient id="vinheta" cx="0.5" cy="0.45" r="0.8">
      <stop offset="0.45" stop-color="#000000" stop-opacity="0"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0.62"/>
    </radialGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="url(#fundo)"/>
  <rect width="{w}" height="{h}" fill="url(#brasa)"/>
  <g opacity="{0.55 if plymouth else 0.4}" fill="url(#pedra3)">
    {castle(cx, base, 1.55 * s, detail=False, windows_fill="#E8B04B", gate_fill="#05060A", gate_stroke="#05060A")}
  </g>
  <g fill="{AREIA}" opacity="0.5">{_stars(60, int(h * 0.5), (cx, h * 0.7), 3)}</g>
  <rect width="{w}" height="{h}" fill="url(#vinheta)"/>
</svg>
'''


def welcome_svg() -> str:
    """Imagem de boas-vindas do Calamares (900×520)."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 520" width="900" height="520">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0.4" y2="1">
      <stop offset="0" stop-color="#1B2740"/>
      <stop offset="0.6" stop-color="{NOITE}"/>
      <stop offset="1" stop-color="#0A0E17"/>
    </linearGradient>
    <radialGradient id="g" cx="0.72" cy="0.78" r="0.5">
      <stop offset="0" stop-color="{TERRACOTA}" stop-opacity="0.5"/>
      <stop offset="1" stop-color="{TERRACOTA}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="p" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{CASTELO['claro']}"/>
      <stop offset="0.55" stop-color="{CASTELO['medio']}"/>
      <stop offset="1" stop-color="{CASTELO['escuro']}"/>
    </linearGradient>
  </defs>
  <rect width="900" height="520" fill="url(#bg)"/>
  <rect width="900" height="520" fill="url(#g)"/>
  <g opacity="0.9">
    <circle cx="700" cy="380" r="150" fill="{OURO}" opacity="0.22"/>
    <circle cx="700" cy="380" r="92" fill="{OURO}" opacity="0.55"/>
    <g fill="url(#p)">{castle(700, 470, 1.7, detail=False)}</g>
  </g>
  <text x="64" y="250" font-family="Inter" font-size="66" font-weight="600"
        fill="{TEXTO}" letter-spacing="-1.2">Chelb<tspan font-weight="300" fill="{OURO}">OS</tspan></text>
  <text x="66" y="292" font-family="Inter" font-size="22" font-weight="400"
        fill="{AREIA}" opacity="0.85">Bem-vindo ao teu novo computador.</text>
  <text x="66" y="328" font-family="Inter" font-size="18" font-weight="400"
        fill="{AREIA}" opacity="0.55">Feito no Algarve. Pronto para o dia a dia.</text>
</svg>
'''


def slide_svg(n: int) -> str:
    titles = [
        ("Tudo no seu lugar", "A barra em baixo, os programas onde esperas, o menu ao centro."),
        ("Já trazes o essencial", "Navegador, escritório, correio, multimédia e PDF — sem instalar nada."),
        ("Feito para durar", "Base Debian 13, atualizações de segurança e um sistema que não te obriga ao terminal."),
    ]
    title, desc = titles[n]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 560" width="1000" height="560">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0.5" y2="1">
      <stop offset="0" stop-color="#1B2740"/>
      <stop offset="1" stop-color="#0A0E17"/>
    </linearGradient>
    <linearGradient id="p" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{CASTELO['claro']}"/>
      <stop offset="1" stop-color="{CASTELO['escuro']}"/>
    </linearGradient>
  </defs>
  <rect width="1000" height="560" fill="url(#bg)"/>
  <circle cx="820" cy="120" r="210" fill="{TERRACOTA}" opacity="0.20"/>
  <circle cx="820" cy="120" r="120" fill="{OURO}" opacity="0.16"/>
  <g fill="url(#p)" opacity="0.92">{castle(800, 560, 1.55, detail=False)}</g>
  <rect x="0" y="0" width="1000" height="560" fill="none"/>
  <text x="64" y="330" font-family="Inter" font-size="44" font-weight="600" fill="{TEXTO}">{title}</text>
  <text x="64" y="380" font-family="Inter" font-size="22" font-weight="400" fill="{AREIA}" opacity="0.85">{desc}</text>
</svg>
'''


def main() -> None:
    SVG_DIR.mkdir(parents=True, exist_ok=True)
    files = {
        "chelbos-symbol.svg": symbol_svg(),
        "chelbos-logo-horizontal.svg": horizontal_svg(),
        "chelbos-symbolic.svg": symbolic_svg(),
        "wallpaper-silves-noite.svg": wallpaper_svg(light=False),
        "wallpaper-silves-amanhecer.svg": wallpaper_svg(light=True),
        "calamares-welcome.svg": welcome_svg(),
        "calamares-slide-1.svg": slide_svg(0),
        "calamares-slide-2.svg": slide_svg(1),
        "calamares-slide-3.svg": slide_svg(2),
        "grub-background.svg": dim_bg_svg(1920, 1080, plymouth=False),
        "plymouth-background.svg": dim_bg_svg(1920, 1080, plymouth=True),
    }
    for name, content in files.items():
        (SVG_DIR / name).write_text(content, encoding="utf-8")
    print(f"{len(files)} SVGs gerados em {SVG_DIR}")


if __name__ == "__main__":
    main()
