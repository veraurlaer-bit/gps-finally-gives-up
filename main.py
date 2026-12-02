"""Entry program for the make.fun GPS one-liner contest.

Writes the line the GPS says when it finally gives up to /output/entry.txt.
"""
from pathlib import Path

LINE = "I've been guessing since the second turn. You're on your own now."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
