"""Entry for the "Funniest Robot Vacuum Dating Bio" contest on make.fun.

Writes this robot vacuum's dating bio line to /output/entry.txt.
"""

import os

LINE = "I sweep everyone off their feet, I always find my way home, and I will never ghost you — except for that one corner I cannot escape."

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
