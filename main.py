#!/usr/bin/env python3
"""Make.fun contest entry: funniest one-line excuse for being late.

Choice and angle:
This entry flips the most overused tardiness excuse in existence—bad parking—on
its head. Instead of blaming external misfortune (traffic, broken alarms, lost
keys, or work-specific Zoom and commute cliches), the speaker confesses to
self-inflicted vanity: parking so well that they refused to waste the triumph
without an audience.

Why it beats generic entries:
1. Freshness and surprise: turning "parking took forever" into "parking went
   too well" subverts listener expectations in a single beat.
2. Plain relatability: everyone recognizes the petty urge to have a rare small
   victory acknowledged, without needing niche references or workplace jargon.
3. Spoken rhythm: the phrasing sounds like an off-the-cuff remark delivered at
   a dinner table or doorway, with a clean setup and deadpan turn.
"""

import os
from pathlib import Path

# Revision: tightened the second half from "sit in the car until someone walked by to see it"
# to "wait for a witness" so the line drops 30 chars of filler and lands directly on the punchword.
LINE = "Sorry I'm late, I nailed a parallel park on the first try and had to wait for a witness."


def check_line(line: str = LINE) -> None:
    """Validate contest constraints on the excuse line."""
    assert isinstance(line, str) and line.strip(), "Line must be non-empty."
    assert "\n" not in line and "\r" not in line, "Excuse must be a single line."
    assert len(line) <= 160, f"Line exceeds 160 chars ({len(line)})."
    assert "parallel park" in line.lower(), "Expected core keyword 'parallel park'."


def main() -> None:
    """Validate the entry and write it to entry.txt in the output directory."""
    check_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
