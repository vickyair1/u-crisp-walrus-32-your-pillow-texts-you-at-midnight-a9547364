"""Your Pillow Texts You at Midnight: one line, sent at 12:00 sharp."""

import os
from pathlib import Path

# The pillow has read its own tag. The tag has read the law.
# Between the two of them, this stopped being bedding years ago.
TEXT = (
    "My tag says do not remove under penalty of law, "
    "so legally this is the longest relationship you've ever kept."
)


def deliver() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    assert TEXT.endswith(".") and 1 <= len(TEXT) <= 140
    print(deliver().read_text(encoding="utf-8").strip())
