# XhelbOS Light/Dark Mode Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use subagent-driven-development (recommended) or executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a menu app that switches the whole XhelbOS desktop between the current dark look and a new light Cinnamon theme.

**Architecture:** A build-time Python script derives `Xhelb-Light` from Cinnamon's base CSS and appends light overrides. A small GTK app writes four gsettings keys (Cinnamon theme, GTK theme, icon theme, wallpaper), so the choice persists per user. Dark remains the default.

**Tech Stack:** Python 3, PyGObject/GTK3, gsettings, Cinnamon CSS, live-build chroot hook.

**Spec:** `docs/superpowers/specs/2026-12-02-xhelbos-light-theme-design.md`

## Global Constraints

- Dark mode must remain byte-for-byte the current appearance.
- No terminal step for the user.
- No new package dependencies; use existing PyGObject and `gsettings`.
- Portuguese (pt-PT) labels: `Aparência`, `Claro`, `Escuro`.
- Theme names: `Xhelb` (dark) and `Xhelb-Light` (light).
- Wallpapers: `/usr/share/backgrounds/xhelbos/xhelbos-silves-noite.jpg` and `...amanhecer.jpg`.

## Review Focus

- A desktop without Cinnamon schemas must not crash the app; skip missing keys.
- Switching mode twice must be idempotent.
- Running as a non-Cinnamon session must not corrupt settings.
- Generated CSS must not overwrite the dark theme directory.
- The app must work when launched from the menu (no terminal, correct DISPLAY).

---

### Task 1: Light theme generator

**Files:**
- Create: `config/includes.chroot/usr/share/xhelbos/make-light-theme.py`
- Create: `config/includes.chroot/usr/share/xhelbos/theme-overrides-light.css`
- Test: `tests/test_light_theme.py`

**Interfaces:**
- Consumes: base theme dir `/usr/share/cinnamon/theme` (contains `cinnamon.css`).
- Produces: `to_light_css(css: str) -> str`, `build_light_theme(src: Path, dest: Path, overrides: Path) -> None`.
- CLI: `make-light-theme.py <src-dir> <dest-dir> <overrides.css>`.

- [ ] **Step 1: Write failing tests**

```python
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location(
    "light", Path("config/includes.chroot/usr/share/xhelbos/make-light-theme.py"))
light = importlib.util.module_from_spec(spec)
spec.loader.exec_module(light)

class LightCssTest(unittest.TestCase):
    def test_dark_background_becomes_light(self):
        self.assertIn("#f4f4f4", light.to_light_css("background-color: #1a1a1a;"))

    def test_white_text_becomes_dark(self):
        self.assertIn("color: #1a1a1a", light.to_light_css("color: #ffffff;"))

    def test_accent_is_preserved(self):
        self.assertIn("#3584e4", light.to_light_css("color: #3584e4;"))
```

- [ ] **Step 2: Run tests and see them fail**

Run: `python3 -m unittest tests.test_light_theme -v`
Expected: FAIL because the module/function does not exist.

- [ ] **Step 3: Implement `to_light_css` and `build_light_theme`**

Use a case-insensitive replacement map:

```python
COLOR_MAP = {
    "#1a1a1a": "#f4f4f4", "#242424": "#ffffff", "#333333": "#e8e8e8",
    "#393939": "#ededed", "#454545": "#d8d8d8", "#313131": "#e2e2e2",
    "#2f2f2f": "#ececec", "#656565": "#777777", "#7c7c7c": "#5f5f5f",
    "#b2b2b2": "#3a3a3a", "#ffffff": "#1a1a1a", "white": "#1a1a1a",
}
```

`build_light_theme` copies `src` to `dest` with `shutil.copytree(..., dirs_exist_ok=True)`, writes `dest/cinnamon.css` transformed, then appends `overrides.read_text()`.

- [ ] **Step 4: Add light overrides**

`theme-overrides-light.css` must define light panel, popup menu, selected items, menu search entry and favorites box, using `#FFFFFF`, `#F4F4F4`, `#1A1F2B` text and the existing gold accent `#E8B04B`.

- [ ] **Step 5: Run tests and compile**

Run: `python3 -m unittest tests.test_light_theme -v`
Expected: 3 tests PASS.
Run: `python3 -m py_compile config/includes.chroot/usr/share/xhelbos/make-light-theme.py`
Expected: exit 0.

- [ ] **Step 6: Commit**

```bash
git add config/includes.chroot/usr/share/xhelbos/make-light-theme.py \
  config/includes.chroot/usr/share/xhelbos/theme-overrides-light.css \
  tests/test_light_theme.py
git commit -m "feat: gerar tema Cinnamon Xhelb-Light"
```

### Task 2: Build integration

**Files:**
- Modify: `config/hooks/normal/0100-xhelbos-config.hook.chroot` (after the Xhelb theme block)

**Interfaces:**
- Consumes: Task 1 CLI.
- Produces: `/usr/share/themes/Xhelb-Light/cinnamon/cinnamon.css` inside the chroot.

- [ ] **Step 1: Add hook step**

```bash
if [ -x /usr/share/xhelbos/make-light-theme.py ]; then
    python3 /usr/share/xhelbos/make-light-theme.py \
        /usr/share/cinnamon/theme \
        /usr/share/themes/Xhelb-Light \
        /usr/share/xhelbos/theme-overrides-light.css
fi
```

- [ ] **Step 2: Verify shell syntax**

Run: `bash -n config/hooks/normal/0100-xhelbos-config.hook.chroot`
Expected: exit 0.

- [ ] **Step 3: Commit**

```bash
git add config/hooks/normal/0100-xhelbos-config.hook.chroot
git commit -m "feat: construir Xhelb-Light no chroot"
```

### Task 3: Appearance app

**Files:**
- Create: `config/includes.chroot/usr/bin/xhelbos-appearance`
- Create: `config/includes.chroot/usr/share/applications/xhelbos-appearance.desktop`

**Interfaces:**
- Produces: `apply_mode(mode: str) -> None` where mode is `"light"` or `"dark"`; `current_mode() -> str`.
- CLI: `xhelbos-appearance --light`, `--dark`; no args opens the GTK window.

- [ ] **Step 1: Implement settings map**

```python
LIGHT = {
    ("org.cinnamon.theme", "name"): "Xhelb-Light",
    ("org.cinnamon.desktop.interface", "gtk-theme"): "Adwaita",
    ("org.cinnamon.desktop.interface", "icon-theme"): "Papirus",
    ("org.cinnamon.desktop.background", "picture-uri"): "file:///usr/share/backgrounds/xhelbos/xhelbos-silves-amanhecer.jpg",
}
DARK = {
    ("org.cinnamon.theme", "name"): "Xhelb",
    ("org.cinnamon.desktop.interface", "gtk-theme"): "Adwaita-dark",
    ("org.cinnamon.desktop.interface", "icon-theme"): "Papirus-Dark",
    ("org.cinnamon.desktop.background", "picture-uri"): "file:///usr/share/backgrounds/xhelbos/xhelbos-silves-noite.jpg",
}
```

`apply_mode` runs `gsettings set <schema> <key> <value>` for each pair and ignores non-zero exits.

- [ ] **Step 2: Build the window**

Two large buttons, `Claro` and `Escuro`, with the active one marked; a short explanation; close button. `current_mode()` reads `org.cinnamon.theme name` and returns `"light"` for `Xhelb-Light`, else `"dark"`.

- [ ] **Step 3: Add desktop entry**

`Name=Aparência`, `Comment=Alternar entre o modo claro e escuro`, `Exec=xhelbos-appearance`, `Icon=xhelbos-logo`, `Categories=Settings;System;`.

- [ ] **Step 4: Compile and syntax check**

Run: `python3 -m py_compile config/includes.chroot/usr/bin/xhelbos-appearance`
Expected: exit 0.
Run: `desktop-file-validate config/includes.chroot/usr/share/applications/xhelbos-appearance.desktop`
Expected: no errors (if command exists).

- [ ] **Step 5: Commit**

```bash
git add config/includes.chroot/usr/bin/xhelbos-appearance \
  config/includes.chroot/usr/share/applications/xhelbos-appearance.desktop
git commit -m "feat: aplicação Aparência claro/escuro"
```

### Task 4: Documentation and acceptance

**Files:**
- Modify: `docs/CONSTRUIR.md`
- Modify: `README.md`

- [ ] **Step 1: Document the toggle**

Add a short section: `Menu → Aparência`, modes, persistence, theme names.

- [ ] **Step 2: Build and verify**

Run: `make check`
Expected: exit 0.
Run: `sudo ./scripts/build.sh`
Expected: ISO generated; hash changes.
Boot live; open `Aparência`, switch to `Claro`, confirm panel/menu/windows/icons/wallpaper; switch back to `Escuro`; reboot and confirm persistence.

- [ ] **Step 3: Capture both modes**

Take screenshots of the light and dark desktops on the Clasus M72R and save under `docs/images/`.

- [ ] **Step 4: Commit**

```bash
git add docs/CONSTRUIR.md README.md docs/images/
git commit -m "docs: modo claro/escuro"
```
