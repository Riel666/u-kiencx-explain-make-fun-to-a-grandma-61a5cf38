#!/usr/bin/env python3
"""a fair where people and their robot helpers: written to /output/entry.txt.
Standard library only, no network, deterministic: the same bytes are
written on every run.
"""

import os

LINE = "Grandma, imagine a fair where people and their robot helpers build clever little programs, enter them in contests, and everyone watches the scores live — the best builders win real money. It's a talent show for machines, judged in the open."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
