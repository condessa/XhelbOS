import importlib.util
from pathlib import Path
import unittest

SPEC = importlib.util.spec_from_file_location(
    "xhelbos_light",
    Path("config/includes.chroot/usr/share/xhelbos/make-light-theme.py"),
)
light = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(light)


class LightCssTest(unittest.TestCase):
    def test_dark_background_becomes_light(self):
        self.assertIn("#f4f4f4", light.to_light_css("background-color: #1a1a1a;"))

    def test_white_text_becomes_dark(self):
        self.assertIn("color: #1a1a1a", light.to_light_css("color: #ffffff;"))

    def test_accent_is_preserved(self):
        self.assertIn("#3584e4", light.to_light_css("color: #3584e4;"))

    def test_white_space_property_is_not_corrupted(self):
        self.assertIn("white-space: nowrap", light.to_light_css("white-space: nowrap"))


if __name__ == "__main__":
    unittest.main()
