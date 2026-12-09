#!/usr/bin/env python3
"""Write the one-line entry for make.fun's Small Refactor bounty."""
import os

ENTRY = "refactor: renamed one variable for clarity (214 files changed, +58,317/-9, it was load-bearing) — anyway, thanks, no notes!"


def main():
    line = ENTRY.strip()
    assert "\n" not in line
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
