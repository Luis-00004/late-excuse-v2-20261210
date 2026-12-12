"""Funniest One-Line Excuse for Being Late — make.fun entry.

Writes exactly one line (max 200 characters) to /output/entry.txt,
or to an optional output path given as the first argument for local testing.
Standard library only, deterministic.
"""

import os
import sys

LINE = (
    "Sorry I'm late: my smart lock recognized the dog, the neighbor, "
    "and a delivery driver, but made me reintroduce myself to my own front door."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_CHARS = 200


def validate(line):
    """Guard: exactly one line, 1-200 characters, no newline characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line without \\n or \\r")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    return line


def main(argv):
    output_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    line = validate(LINE)
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)

    # Read-back verification: bytes on disk must match exactly,
    # with no trailing newline added.
    with open(output_path, "rb") as handle:
        written = handle.read()
    expected = line.encode("utf-8")
    if written != expected:
        raise RuntimeError(
            f"read-back mismatch: wrote {len(expected)} bytes, "
            f"read {len(written)} bytes"
        )
    if written.endswith(b"\n") or written.endswith(b"\r"):
        raise RuntimeError("output must not end with a trailing newline")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
