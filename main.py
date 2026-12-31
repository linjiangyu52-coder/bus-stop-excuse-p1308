"""The Sleeping Grandbaby Clause.

A small program that writes the bus's own one-sentence excuse
for driving right past a waiting rider's stop: the braking
squeal would have woken a baby who finally, finally slept.
"""

import os
import sys

MAX_CHARS = 280

EXCUSE = (
    "Sorry, I saw you waving, but the grandbaby in the back seat "
    "had just fallen asleep after screaming through nine stops "
    "while his grandmother rocked him and hummed, and one squeal "
    "of my brakes would have restarted the tiny air-raid siren "
    "for everybody aboard."
)


def check_one_sentence(text: str) -> None:
    """Fail loudly unless the excuse is a single short sentence."""
    if not text or text != text.strip():
        raise ValueError("excuse must be non-empty with no stray whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, limit is {MAX_CHARS}")
    enders = [ch for ch in text if ch in ".!?"]
    if enders != ["."]:
        raise ValueError(f"excuse must end with exactly one period, got {enders}")
    if "\n" in text:
        raise ValueError("excuse must be a single line")


def main() -> int:
    check_one_sentence(EXCUSE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)
    print(f"wrote {len(EXCUSE)} characters to {path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
