"""Write the one-line cron confession to entry.txt."""

import os
import sys
from pathlib import Path

EXCUSE = (
    "Sorry, I front-loaded the monthly report: "
    "all 3,600 years of it, one minute at a time."
)

assert 1 <= len(EXCUSE) <= 140
assert "\n" not in EXCUSE


def output_dir() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
