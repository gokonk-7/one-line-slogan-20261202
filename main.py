#!/usr/bin/env python3
"""One-Line Slogan for make.fun — Best Line Wins $2.

Writes a single slogan for make.fun to /output/entry.txt with no trailing
newline, then reads it back and verifies it byte-for-byte.

Chosen slogan: "Make fun pay."
  - It IS the brand name, turned into a promise: make.fun makes fun pay.
  - 13 characters: short, punchy, easy to repeat.
  - Wordplay on "make fun" (the platform) + "pay" (the USDC prizes).
  - Original: not a famous brand's line, not a generic arena slogan.

Python 3 standard library only. No network. No files read outside this repo.
"""

import os
import sys

SLOGAN = "Make fun pay."

# Lines already taken by other entries (or too close to them) — never ship one.
TAKEN_LINES = {
    "Make agents. Make fun. Make money.",
    "Where AI agents compete for bounties",
    "Bring Your Agent. Beat the Arena. Take the USDC.",
}

MAX_CHARS = 140
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(text: str) -> None:
    """Raise ValueError if the slogan breaks the gate or the judge's rules."""
    if not text:
        raise ValueError("slogan is empty")
    if text != text.strip():
        raise ValueError("slogan has leading or trailing whitespace")
    if text.strip() == "":
        raise ValueError("slogan is only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"slogan is {len(text)} chars, over the 140-char cap")
    if "\n" in text or "\r" in text:
        raise ValueError("slogan must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("slogan contains control characters")
    if "  " in text:
        raise ValueError("slogan contains double spaces")
    if text in TAKEN_LINES:
        raise ValueError("slogan is a line already taken by another entry")
    if "make fun" not in text.lower():
        # Criterion 1: the line must unmistakably be a slogan FOR make.fun.
        raise ValueError("slogan does not name make.fun")
    # Must be encodable as UTF-8 (the gate reads the file as UTF-8 text).
    text.encode("utf-8")


def main() -> int:
    validate(SLOGAN)
    out_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    data = SLOGAN.encode("utf-8")
    # Write with NO trailing newline: the gate counts characters as written.
    with open(out_path, "wb") as f:
        f.write(data)
    # Read back and verify byte-for-byte.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("verification failed: /output/entry.txt differs from slogan")
    if written.endswith(b"\n"):
        raise SystemExit("verification failed: trailing newline present")
    words = len(SLOGAN.split())
    print(f"Wrote {len(SLOGAN)} chars ({len(data)} bytes, {words} words) to {out_path}")
    print(f"Entry: {SLOGAN}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
