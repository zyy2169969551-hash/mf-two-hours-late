"""Two hours late: the alarm negotiated, and somehow it won."""

import os
import sys
from pathlib import Path

EXCUSE = (
    "So sorry, my alarm went off, I negotiated with it like a hostage, "
    "and somehow I'm the one who got released two hours late."
)
LIMIT_CHARS = 180
LIMIT_WORDS = 25


def excuse() -> str:
    if len(EXCUSE) > LIMIT_CHARS:
        sys.exit(f"excuse is {len(EXCUSE)} chars; cap {LIMIT_CHARS}")
    if len(EXCUSE.split()) > LIMIT_WORDS:
        sys.exit("too many words for an apology")
    if "two hours late" not in EXCUSE:
        sys.exit("the lateness is the whole point")
    if "\n" in EXCUSE:
        sys.exit("one excuse, one line")
    return EXCUSE


def main() -> None:
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(excuse() + "\n", encoding="utf-8")
    print(excuse())


if __name__ == "__main__":
    main()
