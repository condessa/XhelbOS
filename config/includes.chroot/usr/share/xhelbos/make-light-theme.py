#!/usr/bin/env python3
"""Gera o tema Cinnamon Xhelb-Light a partir do tema base do Cinnamon."""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

COLOR_MAP = {
    "#1a1a1a": "#f4f4f4",
    "#242424": "#ffffff",
    "#333333": "#e8e8e8",
    "#393939": "#ededed",
    "#454545": "#d8d8d8",
    "#313131": "#e2e2e2",
    "#2f2f2f": "#ececec",
    "#656565": "#777777",
    "#7c7c7c": "#5f5f5f",
    "#b2b2b2": "#3a3a3a",
    "#ffffff": "#1a1a1a",
    "#fff": "#1a1a1a",
}


def to_light_css(css: str) -> str:
    """Troca a paleta escura do tema base pela equivalente clara."""
    pattern = re.compile(
        "|".join(
            re.escape(key) + r"(?![0-9a-fA-F])"
            for key in sorted(COLOR_MAP, key=len, reverse=True)
        ),
        flags=re.IGNORECASE,
    )
    css = pattern.sub(lambda m: COLOR_MAP[m.group(0).lower()], css)
    # "white" como cor, sem tocar em white-space
    css = re.sub(r"\bwhite\b(?!-)", "#1a1a1a", css, flags=re.IGNORECASE)
    # texto branco translúcido passa a escuro translúcido
    css = re.sub(
        r"color:\s*rgba\(\s*255\s*,\s*255\s*,\s*255\s*,\s*([0-9.]+)\s*\)",
        r"color: rgba(26, 31, 44, \1)",
        css,
        flags=re.IGNORECASE,
    )
    return css


def to_light_svg(svg: str) -> str:
    """Troca ícones brancos do tema escuro por escuros no tema claro."""
    svg = re.sub(r"#ffffff(?![0-9a-fA-F])", "#1a1f2c", svg, flags=re.IGNORECASE)
    svg = re.sub(r"#fff(?![0-9a-fA-F])", "#1a1f2c", svg, flags=re.IGNORECASE)
    return re.sub(r"\bwhite\b", "#1a1f2c", svg, flags=re.IGNORECASE)


def build_light_theme(src: Path, dest: Path, overrides: Path) -> None:
    """Copia o tema base, aplica a paleta clara e junta os ajustes Xhelb."""
    src_css = src / "cinnamon.css"
    if not src_css.is_file():
        raise FileNotFoundError(src_css)
    dest.mkdir(parents=True, exist_ok=True)
    shutil.copytree(src, dest, dirs_exist_ok=True)
    (dest / "cinnamon.css").write_text(to_light_css(src_css.read_text(encoding="utf-8")), encoding="utf-8")
    for svg in dest.rglob("*.svg"):
        svg.write_text(to_light_svg(svg.read_text(encoding="utf-8")), encoding="utf-8")
    if overrides.is_file():
        with (dest / "cinnamon.css").open("a", encoding="utf-8") as fh:
            fh.write("\n" + overrides.read_text(encoding="utf-8"))


def main(argv: list[str]) -> int:
    if len(argv) != 4:
        print(f"uso: {argv[0]} <tema-base> <destino> <overrides.css>", file=sys.stderr)
        return 2
    build_light_theme(Path(argv[1]), Path(argv[2]), Path(argv[3]))
    print(f"tema claro gerado em {argv[2]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
