SHELL := /bin/bash

.PHONY: help doctor assets assets-render build clean check test-iso

help:
	@echo "XhelbOS 12.26 «Silves»"
	@echo ""
	@echo "  make doctor         verificar o ambiente de construção"
	@echo "  make assets         copiar a arte para a árvore de construção"
	@echo "  make assets-render  regenerar a arte a partir dos SVG/fotografia"
	@echo "  make build          construir a ISO (precisa de sudo/root)"
	@echo "  make clean          apagar artefactos de construção"
	@echo "  make check          validações estáticas do projeto"
	@echo "  make test-iso       arrancar a ISO em QEMU (TCG)"

doctor:
	./scripts/doctor.sh

assets:
	./scripts/sync-assets.sh

assets-render:
	./scripts/render-assets.sh

build:
	sudo ./scripts/build.sh

clean:
	sudo lb clean --purge || true
	rm -rf build.log

check:
	@echo "== ficheiros Python"
	@find . -name '*.py' -not -path './.scratch/*' -not -path './chroot/*' \
		-not -path './binary/*' -not -path './cache/*' -not -path './.build/*' \
		-print0 | xargs -0 -r -n1 python3 -m py_compile
	@python3 -m py_compile config/includes.chroot/usr/bin/xhelbos-consent \
		config/includes.chroot/usr/bin/xhelbos-report \
		config/includes.chroot/usr/bin/xhelbos-appearance \
		config/includes.chroot/usr/share/xhelbos/make-light-theme.py
	@rm -rf config/includes.chroot/usr/bin/__pycache__
	@echo "== testes unitários"
	@python3 -m unittest discover -s tests -v
	@echo "== YAML do Calamares"
	@python3 -c "import glob,yaml; [yaml.safe_load(open(f)) for f in glob.glob('config/includes.chroot/etc/calamares/**/*', recursive=True) if f.endswith(('.desc','.conf'))]; print('yaml ok')"
	@echo "== SVG"
	@python3 -c "import glob,xml.dom.minidom; [xml.dom.minidom.parse(f) for f in glob.glob('branding/svg/*.svg')]; print('svg ok')"
	@echo "== shell"
	@for f in scripts/*.sh auto/config config/hooks/normal/*.hook.chroot config/hooks/normal/*.binary config/includes.chroot/usr/bin/xhelbos-install config/includes.chroot/usr/lib/live/config/9990-xhelbos; do bash -n "$$f" || exit 1; done; echo 'shell ok'
	@echo "== listas de pacotes"
	@if grep -h '^!' config/package-lists/*.list.chroot >/dev/null 2>&1; then \
		echo "listas com exclusões não suportadas" >&2; exit 1; \
	else echo 'listas ok'; fi

test-iso:
	@ISO=$$(ls -1t ./*.iso 2>/dev/null | head -n1); \
	if [ -z "$$ISO" ]; then echo "Sem ISO; corre make build" >&2; exit 1; fi; \
	echo "A arrancar $$ISO (fecha a janela para sair)"; \
	qemu-system-x86_64 -m 3072 -smp 2 -cdrom "$$ISO" -boot d -vga std
