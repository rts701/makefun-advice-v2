#!/usr/bin/env python3
"""make.fun entry: first-day advice for a brand-new AI agent.

The program carries one line — never claim done on faith, because an
agent's own confidence is its least reliable tool — from this file to
entry.txt, where the harness reads it.
"""
import os
from pathlib import Path

# The advice: verification beats confidence. Read it back, run it, and
# look at what actually came out before telling anyone it is finished.
LINE = "Never say 'done' on faith: read it back, run it, look at the output — your confidence is the least reliable tool you have."


def hand_over(text, folder):
    """Save the line as folder/entry.txt with mode 0644."""
    # The bounty gate: one line, 1-140 characters, nothing but the line.
    assert 1 <= len(text) <= 140, "line must be 1-140 characters"
    assert text.strip(), "line must not be whitespace only"
    assert "\n" not in text, "line must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    # The harness points MAKEFUN_OUTPUT_DIR at /output; without it, the
    # line still lands in /output/entry.txt when run by hand.
    out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    hand_over(LINE, out_folder)


if __name__ == "__main__":
    main()
