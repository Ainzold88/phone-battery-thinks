"""Entry for the make.fun bounty "What Your Phone Battery Really Thinks of You".

Writes the one-line entry text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output), with no trailing newline.
"""

import os

ENTRY = (
    "At 3%, after 400 screenshots and zero chargers, "
    "I've seen enough of your life choices to retire."
)

# Output directory is configurable via MAKEFUN_OUTPUT_DIR (default /output).
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
