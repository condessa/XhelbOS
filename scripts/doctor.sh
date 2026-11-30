#!/usr/bin/env bash
# Verifica se esta máquina consegue construir o ChelbOS.
set -u

ok()   { printf '  \033[32mok\033[0m   %s\n' "$1"; }
warn() { printf '  \033[33maviso\033[0m %s\n' "$1"; }
fail() { printf '  \033[31mfalha\033[0m %s\n' "$1"; }

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
RC=0

echo "ChelbOS — verificação do ambiente de construção"
echo

if [ "$(id -u)" -eq 0 ]; then ok "a correr como root"; else fail "precisa de root (sudo ./scripts/build.sh)"; RC=1; fi

if command -v lb >/dev/null 2>&1; then ok "live-build instalado"; else fail "falta live-build (apt install live-build)"; RC=1; fi

if command -v debootstrap >/dev/null 2>&1; then ok "debootstrap instalado"; else warn "debootstrap não encontrado (live-build instala-o como dependência)"; fi

if command -v xorriso >/dev/null 2>&1; then ok "xorriso instalado"; else warn "xorriso não instalado (o live-build instala-o no chroot; se falhar: apt install xorriso isolinux mtools)"; fi

FREE_GB=$(df -BG --output=avail "$ROOT" | tail -1 | tr -dc '0-9')
if [ "${FREE_GB:-0}" -ge 15 ]; then ok "${FREE_GB} GB livres em ${ROOT}"; else fail "só ${FREE_GB} GB livres (mínimo 15 GB)"; RC=1; fi

if [ -f config/includes.chroot/usr/share/backgrounds/chelbos/chelbos-silves-noite.jpg ]; then
	ok "arte sincronizada"
else
	warn "arte por sincronizar (corre ./scripts/sync-assets.sh)"
fi

if grep -q 'non-free-firmware' auto/config; then ok "componentes non-free-firmware configurados"; else warn "sem non-free-firmware: o Wi-Fi pode não funcionar"; fi

if curl -fsS --max-time 8 -o /dev/null https://deb.debian.org/debian/ 2>/dev/null; then
	ok "rede até deb.debian.org"
else
	warn "sem acesso a deb.debian.org (verifica proxy/DNS)"
fi

echo
if [ "$RC" -eq 0 ]; then echo "Tudo pronto:  sudo ./scripts/build.sh"; else echo "Corrige os pontos acima antes de construir."; fi
exit "$RC"
