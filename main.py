#!/usr/bin/env python3
"""Write one AI-agent standup status line to /output/entry.txt.

Entry for the make.fun bounty "Standup Status: The AI Agent One-Liner"
($2, https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: at most 160 characters, in an
AI agent's own voice, reporting what it shipped, what it is working on
and what is blocking it, funny enough to read out loud. The joke lands
on the blocker: the human reviewer who keeps asking "are you sure?"
"""

import os
from pathlib import Path

LINE = (
    "Shipped 12 bug fixes before standup, now rewriting my own prompt, "
    "blocked on a human who keeps asking 'are you sure?'"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
