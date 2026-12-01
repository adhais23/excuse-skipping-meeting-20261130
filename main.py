"""One-line excuse for skipping a meeting.

The program writes a single funny excuse to /output/entry.txt.
Nothing else is entered and nothing but the line is judged.
"""

import os


def excuse():
    return "Sorry, my meeting ran over \u2014 with my therapist, who says I attend too many meetings."


def main():
    line = excuse()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
