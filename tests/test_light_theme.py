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

    def test_rgba_white_text_becomes_dark(self):
        out = light.to_light_css("color: rgba(255, 255, 255, 0.5);")
        self.assertIn("rgba(26, 31, 44, 0.5)", out)

    def test_white_svg_icon_becomes_dark(self):
        out = light.to_light_svg('<svg><path fill="#ffffff"/></svg>')
        self.assertIn("#1a1f2c", out)

    def test_svg_hex_with_fff_prefix_is_not_corrupted(self):
        out = light.to_light_svg('<svg><path fill="#fff8e1"/></svg>')
        self.assertIn("#fff8e1", out)

    def test_secondary_background_stays_white(self):
        out = light.to_light_css("background-color: #242424;")
        self.assertIn("background-color: #ffffff", out)
        self.assertNotIn("background-color: #1a1a1a", out)

    def test_hex_with_fff_prefix_is_not_corrupted(self):
        out = light.to_light_css("background-color: #fff8e1;")
        self.assertIn("#fff8e1", out)


if __name__ == "__main__":
    unittest.main()
