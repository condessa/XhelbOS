import importlib.util
from importlib.machinery import SourceFileLoader
from pathlib import Path
import unittest

PATH = Path("config/includes.chroot/usr/bin/xhelbos-appearance")
LOADER = SourceFileLoader("xhelbos_appearance", str(PATH))
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
appearance = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(appearance)


class AppearanceTest(unittest.TestCase):
    def test_light_settings(self):
        settings = appearance.settings_for("light")
        self.assertEqual(settings[("org.cinnamon.theme", "name")], "Xhelb-Light")
        self.assertEqual(settings[("org.cinnamon.desktop.interface", "gtk-theme")], "Adwaita")
        self.assertTrue(settings[("org.cinnamon.desktop.background", "picture-uri")].endswith("amanhecer.jpg"))

    def test_dark_settings(self):
        settings = appearance.settings_for("dark")
        self.assertEqual(settings[("org.cinnamon.theme", "name")], "Xhelb")
        self.assertEqual(settings[("org.cinnamon.desktop.interface", "gtk-theme")], "Adwaita-dark")
        self.assertTrue(settings[("org.cinnamon.desktop.background", "picture-uri")].endswith("noite.jpg"))

    def test_apply_mode_writes_every_key(self):
        calls = []
        appearance.apply_mode("light", runner=lambda cmd, **kw: calls.append(cmd))
        self.assertEqual(len(calls), 4)
        self.assertIn(["gsettings", "set", "org.cinnamon.theme", "name", "Xhelb-Light"], calls)

    def test_invalid_mode_is_rejected(self):
        with self.assertRaises(ValueError):
            appearance.settings_for("sepia")


if __name__ == "__main__":
    unittest.main()
