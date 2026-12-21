"""Sleeping Alarm entry: one excuse line for make.fun."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, woke at 9:40. I'd solved my 6:10 alarm like a captcha "
    "and hit snooze to prove I was human."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140 and "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Exact bytes, no trailing newline: the gate counts characters.
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
