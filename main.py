"""One Line: The Fridge at Midnight.

The grader runs this program and judges the single sentence it
writes to /output/entry.txt (UTF-8, 1 to 280 characters) against
the other entries two at a time.
"""

import os

LINE = (
    "I opened the fridge at midnight for a glass of water and "
    "came to eating shredded cheese over the sink like a "
    "raccoon with a mortgage."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local run without a writable /output: show the line instead.
        print(LINE)


if __name__ == "__main__":
    main()
