#!/usr/bin/env python3
"""Moon's Review of Earth (v2) — one line, max 140 characters.

Writes the Moon's one-line review of Earth to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, default /output).
"""
import os

LINE = (
    "12 men hauled 382 kilos of me to Houston labs, "
    "and in 57 years not one of them has said thanks."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
