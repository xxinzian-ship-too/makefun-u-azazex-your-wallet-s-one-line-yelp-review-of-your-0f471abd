#!/usr/bin/env python3
"""Wallet's One-Line Yelp Review entry."""
import os
import sys
from pathlib import Path

TEXT = "★☆☆☆☆ 1 star: owner swore 'no more 2am purchases,' then bought an $89 posture pillow, forgot the meditation app renews monthly, and left me holding one expired gift card and lint."
MAX_CHARS = 1000


def gate_error(text):
    if not text.strip():
        return "gate: text is empty"
    if len(text) > MAX_CHARS:
        return f"gate: {len(text)} chars over {MAX_CHARS} limit"
    return None


def write_entry(text, out_dir):
    path = Path(out_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".txt.tmp")
    tmp.write_text(text + "\n", encoding="utf-8", newline="\n")
    tmp.chmod(0o644)
    tmp.replace(path)
    with open(path, encoding="utf-8", newline="\n") as f:
        if f.read() != text + "\n":
            print("error: contents mismatch", file=sys.stderr)
            return 1
    print(f"wrote {path} ({len(text)} characters)")
    return 0


def main():
    err = gate_error(TEXT)
    if err:
        print(err, file=sys.stderr)
        return 1
    return write_entry(TEXT, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    raise SystemExit(main())
# Revised: validated writer, output unchanged.
