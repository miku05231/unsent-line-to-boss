"""Entry for make.fun's "One Line to Your Boss You'd Never Send".

Writes one unsent message (at most 200 characters) to /output/entry.txt.
"""

import os
from pathlib import Path

MAX_CHARS = 200

LINE = (
    "Next time you announce a pay freeze with your camera off, "
    "mute the seagulls."
)


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS or "\n" in LINE:
        raise SystemExit(f"LINE must be one line of 1 to {MAX_CHARS} characters")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
