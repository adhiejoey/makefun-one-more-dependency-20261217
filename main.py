"""In defence of one more tiny package — the supervisor joke, in one line."""

import os
from pathlib import Path

# Four beats: the ask, the trivial job, the download count, the promotion.
REASONS = (
    "Just one more dependency:",
    "it only checks if a string is empty,",
    "but with 2.1M downloads a week,",
    "emotionally it's my supervisor now.",
)

LINE = " ".join(REASONS)


def write_entry(text):
    """Write the one-liner to entry.txt under the grader's output folder."""
    raw = os.getenv("MAKEFUN_OUTPUT_DIR", "")
    if raw:
        folder = Path(raw)
    elif Path("/output").is_dir():
        folder = Path("/output")
    else:
        folder = Path("output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry(LINE)
    print(LINE)
