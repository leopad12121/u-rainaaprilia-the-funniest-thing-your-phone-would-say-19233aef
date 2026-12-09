#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes one line (the funniest thing a phone would say if it could talk) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it to stdout.
Deterministic: same bytes every run.
"""

import os
import sys

LINE = (
    "You dropped me in the toilet, blamed the case, and left me overnight "
    "in a bag of rice. My screen works fine. Your judgment does not."
)

TEXT = LINE.strip() + "\n"


def validate(text: str) -> str | None:
    """Check the line against the competition gate.

    Returns an error message naming the failing rule, or None if valid.
    """
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"line is not valid UTF-8: {exc}"
    body = text.strip()
    if "\n" in body:
        return "line must be a single line"
    if len(body) < 1 or len(body) > 199:
        return f"line is {len(body)} chars, outside the 1-199 char gate"
    return None


def main() -> int:
    error = validate(TEXT)
    if error is not None:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    print(TEXT, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
