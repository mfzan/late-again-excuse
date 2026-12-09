#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off (make.fun).

Writes a single funny one-line excuse for arriving late to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

The entry is one sentence, under 140 characters: laugh first,
believability second.
"""

import os
import sys

# The excuse. One sentence, 124 characters.
EXCUSE = (
    "Sorry I'm late \u2014 my GPS sent me to a stranger's job interview, "
    "and I was too polite to leave before they offered me the job."
)

MAX_CHARS = 140


def validate(text: str) -> None:
    """Check the entry is one non-empty sentence under 140 characters."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    stripped = text.strip()
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 140 limit")
    # One sentence means one line with exactly one sentence-terminating
    # mark, and it must be the final character (no hidden second
    # sentence, no trailing newline smuggled inside the entry).
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    terminators = sum(stripped.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or stripped[-1] not in (".", "!", "?"):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Only create the directory if needed; never chmod it: the grader
    # owns it (root-owned, merely writable) and chmod would raise
    # PermissionError and fail the run.
    os.makedirs(out_dir, exist_ok=True)

    validate(EXCUSE)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    # The grader collects the output as another user (65534:65534),
    # so the file itself must be world-readable.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
