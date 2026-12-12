"""Funniest loading-screen tip for real life entry."""

import os

TIP = "Tip: replace the smoke-alarm battery before 3 a.m. — the chirp is a boss fight you'll enter barefoot, one-socked, holding a chair."


def write_tip(path):
    """Write the tip text to one destination path."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TIP)


def main():
    os.makedirs("/output", exist_ok=True)
    write_tip("/output/entry.txt")
    try:
        write_tip("entry.txt")
    except OSError:
        pass


if __name__ == "__main__":
    main()
