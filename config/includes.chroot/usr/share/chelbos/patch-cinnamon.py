#!/usr/bin/env python3
"""Ajusta os defaults dos applets do Cinnamon para o layout ChelbOS."""
import json
from pathlib import Path

APPLETS = Path("/usr/share/cinnamon/applets")


def patch(path: Path, values: dict) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    for key, default in values.items():
        if key not in data:
            raise SystemExit(f"{path}: chave ausente: {key}")
        data[key]["default"] = default
    path.write_text(json.dumps(data, indent=4, ensure_ascii=False) + "\n", encoding="utf-8")


patch(APPLETS / "menu@cinnamon.org" / "settings-schema.json", {
    "menu-custom": True,
    "menu-icon": "chelbos-symbolic",
    "menu-label": "",
})

patch(APPLETS / "grouped-window-list@cinnamon.org" / "settings-schema.json", {
    "pinned-apps": [
        "firefox-esr.desktop",
        "nemo.desktop",
        "org.gnome.Terminal.desktop",
        "libreoffice-writer.desktop",
        "org.gnome.Software.desktop",
    ],
    "title-display": 1,
    "super-num-hotkeys": True,
})
