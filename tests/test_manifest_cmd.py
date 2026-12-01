import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from mpx_tool.cli import build_parser
from mpx_tool.commands.manifest_cmd import cmd_update_manifest


class ManifestCommandTests(unittest.TestCase):
    def test_interactive_artwork_hint_covers_hosting_sizes_and_skipping(self):
        with tempfile.TemporaryDirectory() as directory:
            skill_dir = Path(directory)
            (skill_dir / "manifest.json").write_text(
                json.dumps(
                    {
                        "skill_type": "WASM",
                        "slug": "demo",
                        "title": "Demo",
                        "version": "1.0.0",
                        "readme": "",
                        "tags": [],
                        "icon_url": "",
                        "banner_url": "",
                    }
                ),
                encoding="utf-8",
            )
            args = build_parser().parse_args(["update-manifest", str(skill_dir)])
            output = io.StringIO()
            with (
                patch("mpx_tool.commands.manifest_cmd.sys.stdin.isatty", return_value=True),
                patch("mpx_tool.commands.manifest_cmd.prompt", side_effect=lambda _question, default: default),
                contextlib.redirect_stdout(output),
            ):
                cmd_update_manifest(args)

            hint = output.getvalue()
            self.assertIn("icon 512x512 px; banner 1600x900 px; both must be WebP", hint)
            self.assertIn("https://www.pasteboard.co/", hint)
            self.assertIn("Copy image link", hint)
            self.assertIn("proper CDN will be implemented soon", hint)
            self.assertIn("Press Enter to skip a blank field or keep its current URL", hint)
            self.assertIn("No changes", hint)


if __name__ == "__main__":
    unittest.main()
