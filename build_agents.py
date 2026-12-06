#!/usr/bin/env python3
"""Build AGENTS.md by concatenating the root fragment files in a fixed order."""

from pathlib import Path

SOURCES = (
    "environment.md",
    "general.md",
    "subagents.md",
    "style.md",
    "markdown.md",
    "comment.md",
    "git.md",
)


def build(root: Path) -> Path:
    parts = [(root / name).read_text(encoding="utf-8").rstrip("\n") for name in SOURCES]
    output = root / "AGENTS.md"
    output.write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    return output


if __name__ == "__main__":
    print(build(Path(__file__).resolve().parent))
