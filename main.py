"""Writes one sticky-note line for whoever finds the bathroom mirror first."""

import os
from pathlib import Path

# The whole entry: a compliment with bedhead in it, because a note that
# pretends mornings are tidy would not survive contact with a real mirror.
MIRROR_NOTE = (
    "Morning, gorgeous. Your hair is doing parkour again, "
    "but honestly? It's working. Coffee's ready when you are."
)


def sticky_note() -> str:
    """Return the note exactly as it would be scrawled on the sticky pad."""
    # One line only: a sticky note that needs a second line has already
    # lost to the toothpaste splatter competing for mirror space.
    assert "\n" not in MIRROR_NOTE
    return MIRROR_NOTE.strip()


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(sticky_note() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
