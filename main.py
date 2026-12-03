"""One-line office joke entry for make.fun.

The angle: an hour's commute buys "collaboration", which is then spent
hiding in a glass room and video-calling someone visible through the
wall. Written deterministically to /output/entry.txt (OUTPUT_DIR
overrides locally).
"""

import os
import sys
from pathlib import Path

# Assembled from setup and punchline so each beat can be checked on its
# own; the joined joke must stay exactly 132 characters, one line.
# Three escalating beats: commute, glass room, video-call through glass.
SETUP = "I commute an hour for 'collaboration,' hide in a glass focus room "
PUNCHLINE = "for privacy, then video-call the coworker waving through the wall."
JOKE = SETUP + PUNCHLINE

EXPECTED_LENGTH = 132
REQUIRED_MARKERS = ("commute", "collaboration", "glass focus room", "video-call")


def validate(joke: str) -> str:
    """Gate the entry: one line, exact length, all beats present."""
    if "\n" in joke or "\r" in joke or joke != joke.strip():
        raise ValueError("joke must be one unpadded line")
    if len(joke) != EXPECTED_LENGTH:
        raise ValueError(f"joke is {len(joke)} chars, want {EXPECTED_LENGTH}")
    for marker in REQUIRED_MARKERS:
        if marker not in joke:
            raise ValueError(f"missing beat: {marker}")
    if not joke.endswith("through the wall."):
        raise ValueError("punchline must end on the wall image")
    return joke


def main() -> int:
    try:
        entry = validate(JOKE)
    except ValueError as exc:
        print(f"entry fails the gate: {exc}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes((entry + "\n").encode("utf-8"))
    if target.read_bytes() != (entry + "\n").encode("utf-8"):
        print("entry.txt bytes differ from the entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
