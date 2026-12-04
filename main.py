#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes the single funniest late-for-work excuse -- one line -- to
/output/entry.txt. Deterministic: the same line every run. Pure
standard library only.
"""

import os
import sys

EXCUSE = (
    "My alarm clock filed for early retirement, and I respected its decision."
)

MAX_CHARS = 120


def validate_excuse(text: str) -> None:
    """Check the excuse is exactly one line and 1 to 120 characters.

    Exits non-zero with a clear error if the check fails, so a bad
    line never reaches the output file.
    """
    # Length gate first: an over-long excuse fails on size whatever its
    # shape, so the size error is the honest one; the shape checks follow.
    if len(text) > MAX_CHARS:
        print(
            f"error: excuse must be at most {MAX_CHARS} characters, "
            f"got {len(text)}",
            file=sys.stderr,
        )
        sys.exit(1)
    lines = text.splitlines()
    if len(lines) != 1:
        print(
            f"error: excuse must be exactly one line, got {len(lines)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if not text.strip():
        print("error: excuse must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if text != text.strip():
        print("error: excuse must not start or end with whitespace",
              file=sys.stderr)
        sys.exit(1)


def main() -> None:
    validate_excuse(EXCUSE)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
