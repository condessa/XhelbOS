#!/usr/bin/env bash
# Constrói a ISO do XhelbOS. Tem de correr como root (live-build precisa de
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

# Sanidade: se o chroot ficou a meio (ex.: só o debootstrap), o build "passa"
# mas não gera imagem utilizável. Melhor parar e pedir limpeza total.
if [ -f chroot/var/lib/dpkg/status ]; then
	COUNT="$(grep -c '^Package:' chroot/var/lib/dpkg/status || true)"
	if [ "${COUNT:-0}" -lt 1000 ]; then
		echo "chroot incompleto (${COUNT} pacotes). Corre primeiro:" >&2
		echo "  sudo lb clean --purge" >&2
		exit 1
	fi
fi

"${ROOT}/scripts/sync-assets.sh"

# A fase binária é barata e garante que a ISO é mesmo regenerada com o nome
# e o conteúdo atuais (evita ficar com uma ISO antiga em cache).
lb clean --binary || true

echo "==> lb config (auto/config)"
lb config

echo "==> lb build"
lb build 2>&1 | tee build.log

ISO="$(ls -1t ./*.hybrid.iso 2>/dev/null | head -n1 || true)"
if [ -z "${ISO}" ]; then
	ISO="$(ls -1t ./*.iso 2>/dev/null | grep -v '\.sha256$' | head -n1 || true)"
fi
if [ -n "${ISO}" ]; then
	# Nome final sem o sufixo .hybrid do live-build
	case "${ISO}" in
		*.hybrid.iso) FINAL="${ISO%.hybrid.iso}.iso" ;;
		*) FINAL="${ISO}" ;;
	esac
	[ "${ISO}" != "${FINAL}" ] && mv -f "${ISO}" "${FINAL}"
	sha256sum "${FINAL}" > "${FINAL}.sha256"
	echo
	echo "ISO criada: ${FINAL}"
	echo "Tamanho:    $(du -h "${FINAL}" | cut -f1)"
	echo "SHA256:     $(cut -d' ' -f1 "${FINAL}.sha256")"
else
	echo "A construção terminou mas não encontrei a ISO." >&2
	exit 1
fi
