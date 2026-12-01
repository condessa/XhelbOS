#!/usr/bin/env bash
# Copia a arte final para a árvore de construção do live-build.
# A arte fotográfica é pré-renderizada (branding/ready) e os ícones são
# rasterizados a partir dos SVG (branding/png), para que a construção da ISO
# não dependa de Python, Pillow ou rsvg.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
READY="${ROOT}/branding/ready"
PNG="${ROOT}/branding/png"
SVG="${ROOT}/branding/svg"
CH="${ROOT}/config/includes.chroot"
BIN="${ROOT}/config/includes.binary"

need() { [ -e "$1" ] || { echo "falta ${1}; corre scripts/render-assets.sh" >&2; exit 1; }; }
for f in "${READY}/wallpaper/xhelbos-silves-noite.jpg" \
         "${READY}/wallpaper/xhelbos-silves-amanhecer.jpg" \
         "${READY}/lightdm.jpg" \
         "${READY}/grub-background.png" \
         "${READY}/plymouth-background.png" \
         "${READY}/glow.png" \
         "${READY}/calamares/welcome.png" \
         "${PNG}/xhelbos-logo-256.png" \
         "${PNG}/xhelbos-logo-horizontal.png"; do
	need "$f"
done

install -d \
	"${CH}/usr/share/backgrounds/xhelbos" \
	"${CH}/usr/share/xhelbos" \
	"${CH}/usr/share/pixmaps" \
	"${CH}/usr/share/plymouth/themes/xhelbos" \
	"${CH}/etc/calamares/branding/xhelbos" \
	"${BIN}/boot/grub/themes/xhelbos"

# Fundos
install -m 0644 "${READY}/wallpaper/xhelbos-silves-noite.jpg" "${CH}/usr/share/backgrounds/xhelbos/xhelbos-silves-noite.jpg"
install -m 0644 "${READY}/wallpaper/xhelbos-silves-amanhecer.jpg" "${CH}/usr/share/backgrounds/xhelbos/xhelbos-silves-amanhecer.jpg"
install -m 0644 "${READY}/lightdm.jpg" "${CH}/usr/share/backgrounds/xhelbos/xhelbos-login.jpg"

# Logótipos
install -m 0644 "${PNG}/xhelbos-logo-256.png" "${CH}/usr/share/xhelbos/logo-simbolo.png"
install -m 0644 "${PNG}/xhelbos-logo-256.png" "${CH}/usr/share/pixmaps/xhelbos-logo.png"
install -m 0644 "${PNG}/xhelbos-logo-horizontal.png" "${CH}/usr/share/xhelbos/logo-horizontal.png"
install -m 0644 "${SVG}/xhelbos-symbol.svg" "${CH}/usr/share/xhelbos/logo.svg"

for size in 16 24 32 48 64 128 256 512; do
	dir="${CH}/usr/share/icons/hicolor/${size}x${size}/apps"
	install -d "$dir"
	install -m 0644 "${PNG}/xhelbos-logo-${size}.png" "${dir}/xhelbos-logo.png"
done
install -d "${CH}/usr/share/icons/hicolor/scalable/apps" "${CH}/usr/share/icons/hicolor/scalable/actions"
install -m 0644 "${SVG}/xhelbos-symbol.svg" "${CH}/usr/share/icons/hicolor/scalable/apps/xhelbos-logo.svg"
install -m 0644 "${SVG}/xhelbos-symbolic.svg" "${CH}/usr/share/icons/hicolor/scalable/apps/xhelbos-symbolic.svg"
install -m 0644 "${SVG}/xhelbos-symbolic.svg" "${CH}/usr/share/icons/hicolor/scalable/actions/xhelbos-symbolic.svg"

# Plymouth
install -m 0644 "${READY}/plymouth-background.png" "${CH}/usr/share/plymouth/themes/xhelbos/background.png"
install -m 0644 "${PNG}/xhelbos-logo-horizontal.png" "${CH}/usr/share/plymouth/themes/xhelbos/logo.png"
install -m 0644 "${READY}/glow.png" "${CH}/usr/share/plymouth/themes/xhelbos/glow.png"

# GRUB
install -m 0644 "${READY}/grub-background.png" "${BIN}/boot/grub/themes/xhelbos/background.png"
install -m 0644 "${READY}/grub-splash.png" "${BIN}/boot/grub/themes/xhelbos/splash.png"
for sel in "${READY}"/grub/select_*.png; do
	install -m 0644 "$sel" "${BIN}/boot/grub/themes/xhelbos/$(basename "$sel")"
done

# Calamares
install -m 0644 "${READY}/calamares/welcome.png" "${CH}/etc/calamares/branding/xhelbos/welcome.png"
install -m 0644 "${PNG}/xhelbos-logo-256.png" "${CH}/etc/calamares/branding/xhelbos/logo.png"
install -m 0644 "${PNG}/xhelbos-logo-64.png" "${CH}/etc/calamares/branding/xhelbos/icon.png"
for n in 1 2 3; do
	install -m 0644 "${READY}/calamares/slide${n}.png" "${CH}/etc/calamares/branding/xhelbos/slide${n}.png"
done

echo "Arte sincronizada para config/includes.chroot e config/includes.binary."
