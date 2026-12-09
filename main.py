"""One Line, One Excuse: The AI Runs Late.

Writes the funniest single-line excuse an AI assistant can give for being
late to work to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line is validated against the bounty gate before writing: UTF-8 text,
1 to 140 characters, not only whitespace, exactly one line.
"""

import os
import sys

LINE = "I hit snooze 47 times because every alarm was technically a new prompt, and I answer every prompt."

MIN_CHARS = 1
MAX_CHARS = 140


def validate(line: str) -> None:
    """Raise ValueError if the line fails the bounty gate."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    n = len(line)
    if n < MIN_CHARS or n > MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {n}")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip check: what was written must pass the gate as read back.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    validate(written)
    if written != LINE:
        raise ValueError("round-trip mismatch: written text differs from LINE")
    print(f"wrote {len(LINE)} chars ({len(LINE.encode('utf-8'))} bytes) to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
