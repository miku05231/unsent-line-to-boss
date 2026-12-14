"""Entry for make.fun's "One Line to Your Boss You'd Never Send".

Writes one unsent message (at most 200 characters) to /output/entry.txt.
"""

import os
from pathlib import Path

MAX_CHARS = 200

LINE = (
    'You wrote "we need to talk Monday" at 5:52 on Friday, '
    "so we listed the house, and it was about the microwave."
)


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS or "\n" in LINE:
        raise SystemExit(f"LINE must be one line of 1 to {MAX_CHARS} characters")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
