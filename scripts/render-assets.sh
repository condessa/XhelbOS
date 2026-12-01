#!/usr/bin/env bash
# Rasteriza os SVG do XhelbOS e regenera a arte fotográfica (opcional).
# Só é necessário para alterar a identidade visual; a arte final já está
# versionada em branding/png e branding/ready.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

echo "==> A gerar SVG a partir de branding/art.py"
python3 branding/art.py

RSVG="$(command -v rsvg-convert || true)"
if [ -z "$RSVG" ]; then
	echo "rsvg-convert não encontrado. Instala librsvg2-bin e volta a tentar." >&2
	exit 1
fi

echo "==> A rasterizar logótipos"
mkdir -p branding/png
for size in 16 24 32 48 64 128 256 512; do
	"$RSVG" -w "$size" -h "$size" branding/svg/xhelbos-symbol.svg \
		-o "branding/png/xhelbos-logo-${size}.png"
done
"$RSVG" branding/svg/xhelbos-logo-horizontal.svg \
	-o branding/png/xhelbos-logo-horizontal.png
"$RSVG" -w 256 -h 256 branding/svg/xhelbos-symbol.svg -o branding/png/xhelbos-logo-256.png

echo "==> A gerar diapositivos do instalador (imagens_splash)"
python3 branding/slides.py

echo "==> A gerar imagens 9-slice do menu GRUB"
python3 branding/grub_theme.py

echo "==> A regenerar arte fotográfica (requer Pillow e numpy)"
if python3 -c "import PIL, numpy" 2>/dev/null; then
	python3 branding/photo.py
else
	echo "Pillow/numpy ausentes: mantenho branding/ready tal como está." >&2
fi

echo "==> A sincronizar arte para a árvore de construção"
"${ROOT}/scripts/sync-assets.sh"
