"""Entry point for the make.fun contest "One Line on Next Week: Bitcoin and AI Agents".

Reads the contest sentence from entry.txt and writes it verbatim
to /output/entry.txt, with a write-back check that the output
matches the input byte for byte.
"""

import os

ENTRY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
OUTPUT_FILE = "/output/entry.txt"
MAX_CHARS = 160


def load_line():
    with open(ENTRY_FILE, encoding="utf-8") as f:
        line = f.readline()
    if not line.strip():
        raise ValueError("entry line is empty")
    if len(line.strip()) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line.strip())} chars, exceeds MAX_CHARS={MAX_CHARS}"
        )
    return line


def main():
    line = load_line()
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Write-back verification: re-read and require byte-exact match.
    with open(OUTPUT_FILE, encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("verification failed: /output/entry.txt does not match entry.txt line")


if __name__ == "__main__":
    main()
