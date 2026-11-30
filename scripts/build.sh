#!/usr/bin/env bash
# Constrói a ISO do ChelbOS. Tem de correr como root (live-build precisa de
# chroot, debootstrap e montagens).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

if [ "$(id -u)" -ne 0 ]; then
	echo "Este script precisa de root:  sudo ./scripts/build.sh" >&2
	exit 1
fi
if ! command -v lb >/dev/null 2>&1; then
	echo "Falta o live-build:  apt install live-build" >&2
	exit 1
fi

"${ROOT}/scripts/sync-assets.sh"

echo "==> lb config (auto/config)"
lb config

echo "==> lb build"
lb build 2>&1 | tee build.log

ISO="$(ls -1t ./*.hybrid.iso 2>/dev/null | head -n1 || true)"
if [ -n "${ISO}" ]; then
	# Nome final sem o sufixo .hybrid do live-build
	FINAL="${ISO%.hybrid.iso}.iso"
	mv -f "${ISO}" "${FINAL}"
	sha256sum "${FINAL}" > "${FINAL}.sha256"
	echo
	echo "ISO criada: ${FINAL}"
	echo "Tamanho:    $(du -h "${FINAL}" | cut -f1)"
	echo "SHA256:     $(cut -d' ' -f1 "${FINAL}.sha256")"
else
	echo "A construção terminou mas não encontrei a ISO." >&2
	exit 1
fi
