#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one line, at most 140 characters."""

LINE = "In 2027 I queued four hours outside the food bank while a dozen eggs hit $19, and the woman ahead of me paid rent in tinned beans."


def main():
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    assert 1 <= len(LINE) <= 140, f"entry line is {len(LINE)} chars, must be 1-140"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
