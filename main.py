#!/usr/bin/env python3
"""One-line Yelp review, spoken by a pack of instant noodles."""

import os
from pathlib import Path

ENTRY = (
    "★★☆☆☆ Third packet this week: boiled at 2:07am beside an unwashed mug, "
    "essay due at nine. Five stars for loyalty, two because I'm not a meal "
    "plan, I'm a cry for help."
)


def validate(entry: str) -> None:
    """Enforce the brief: exactly one line, at most 198 characters.

    The 198-character cap leaves room for the trailing newline so the
    written file stays within the 199-character limit.
    """
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > 198:
        raise ValueError(f"entry is {len(entry)} characters; limit is 198")


def resolve_output_path() -> Path:
    """Return where entry.txt should go, falling back to the cwd.

    If MAKEFUN_OUTPUT_DIR is set but unusable (missing, not a directory,
    or not writable), fall back to the current working directory rather
    than failing the run.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        candidate = Path(configured)
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            if candidate.is_dir() and os.access(candidate, os.W_OK):
                return candidate / "entry.txt"
        except OSError:
            pass
    return Path.cwd() / "entry.txt"


def main() -> None:
    validate(ENTRY)
    expected = (ENTRY + "\n").encode("utf-8")
    output_path = resolve_output_path()
    try:
        output_path.write_bytes(expected)
    except OSError:
        # Last-resort fallback if the chosen directory rejects the write.
        output_path = Path.cwd() / "entry.txt"
        output_path.write_bytes(expected)
    # Read back and verify the exact bytes that landed on disk.
    actual = output_path.read_bytes()
    if actual != expected:
        raise RuntimeError(
            f"read-back mismatch for {output_path}: "
            f"wrote {len(expected)} bytes, read {len(actual)} bytes"
        )
    print(ENTRY)


if __name__ == "__main__":
    main()
