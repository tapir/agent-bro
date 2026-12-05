import tempfile
import unittest
from pathlib import Path

import build_agents


class BuildAgentsTest(unittest.TestCase):
    def test_writes_sources_in_order_with_single_trailing_newline(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for section in (
                "comment",
                "environment",
                "general",
                "git",
                "markdown",
                "style",
            ):
                (root / f"{section}.md").write_text(f"{section}\n\n", encoding="utf-8")

            output = build_agents.build(root).read_text(encoding="utf-8")

            self.assertEqual(
                output,
                "environment\n\ngeneral\n\nstyle\n\nmarkdown\n\ncomment\n\ngit\n",
            )

    def test_missing_source_leaves_existing_output_untouched(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / build_agents.SOURCES[0]).write_text("one\n", encoding="utf-8")
            output = root / "AGENTS.md"
            output.write_text("previous\n", encoding="utf-8")

            with self.assertRaises(FileNotFoundError):
                build_agents.build(root)

            self.assertEqual(output.read_text(encoding="utf-8"), "previous\n")


if __name__ == "__main__":
    unittest.main()
