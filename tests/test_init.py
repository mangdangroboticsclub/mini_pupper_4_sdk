import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from mpx_tool.cli import build_parser
from mpx_tool.commands.move.init import cmd_move_init
from mpx_tool.commands.web.init import cmd_web_init


class InitCommandTests(unittest.TestCase):
    def assert_artwork_hint(self, output):
        self.assertIn("icon 512x512 px; banner 1600x900 px; both must be WebP", output)
        self.assertIn("https://www.pasteboard.co/", output)
        self.assertIn("Copy image link", output)
        self.assertIn("proper CDN will be implemented soon", output)
        self.assertIn("Press Enter to skip a blank field or keep its current URL", output)

    def test_move_init_prints_artwork_hint(self):
        with tempfile.TemporaryDirectory() as directory:
            output_dir = Path(directory) / "dance"
            args = build_parser().parse_args(["move", "init", "dance", "--dir", str(output_dir), "--yes"])
            output = io.StringIO()
            with (
                patch("mpx_tool.commands.move.init.check_slug_collision", return_value=False),
                contextlib.redirect_stdout(output),
            ):
                cmd_move_init(args)

            self.assert_artwork_hint(output.getvalue())
            self.assertTrue((output_dir / "manifest.json").is_file())

    def test_web_init_prints_artwork_hint(self):
        with tempfile.TemporaryDirectory() as directory:
            output_dir = Path(directory) / "shop"
            args = build_parser().parse_args(["web", "init", "shop.example.com", "--dir", str(output_dir), "--yes"])
            output = io.StringIO()
            with (
                patch("mpx_tool.commands.web.init.check_slug_collision", return_value=False),
                contextlib.redirect_stdout(output),
            ):
                cmd_web_init(args)

            self.assert_artwork_hint(output.getvalue())
            self.assertTrue((output_dir / "manifest.json").is_file())


if __name__ == "__main__":
    unittest.main()
