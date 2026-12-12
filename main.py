"""Pillow Armor: a loading-screen tip for getting through everyday adult life.

The program writes a single original tip to ``entry.txt`` inside the
output directory. The output directory comes from the ``OUTPUT_DIR``
environment variable when it is set and falls back to ``/output``, which
is where the competition harness expects the entry text.
"""

import os
from pathlib import Path

# The entry itself: one sentence, second person, fake-helpful game-tip
# voice, with the comic turn saved for the final clause. Adulthood's
# quietest boss fight is waking up injured by your own bed, so the tip
# treats the pillow as defensive gear rather than bedroom decoration.
TIP = (
    "Choose your pillow like armor: sleeping wrong now deals "
    "fall damage to your back."
)


def validate(tip: str) -> None:
    """Check the entry against the contest limits before writing it."""
    words = tip.split()
    assert 1 <= len(words) <= 25, "tip must be at most 25 words"
    assert tip.endswith("."), "tip must end as a complete sentence"
    assert tip.count(".") == 1, "tip must be a single sentence"


def main() -> None:
    """Write the one-sentence tip to the output directory."""
    validate(TIP)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(TIP + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
