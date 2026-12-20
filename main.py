#!/usr/bin/env python3
"""The funniest text your dog would send you, if your dog had a phone."""

from pathlib import Path

LINE = (
    "i watched you hide the pill in the cheese. i ate the cheese around it "
    "like a surgeon and left the pill on your pillow. checkmate, mother."
)


def main() -> None:
    assert len(LINE) <= 160, f"line is {len(LINE)} characters, over the 160 limit"
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
