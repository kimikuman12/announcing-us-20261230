#!/usr/bin/env python3
"""Announcing Us - one-sentence excuse from the bus itself.

Writes the single entry sentence to entry.txt in MAKEFUN_OUTPUT_DIR
(or /output when set by the harness, else the current directory).
Deterministic: same bytes every run.
"""
import os

TEXT = (
    "Forgive me, I saw you waving at 7:57, but my brakes squealed so "
    "loudly that stopping felt like announcing us, and I am not ready "
    "for that."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
