#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single office-life joke to /output/entry.txt.
Gate: 1-200 characters of UTF-8 text, a single line.
"""

LINE = "Our 9 a.m. standup has lasted 47 minutes every day since March — we stopped calling it a standup; Dave just brings a pillow now."
# Specific numbers (9 a.m., 47 minutes, March) + a named colleague (Dave) +
# a three-beat escalation: standup -> not a standup -> pillow. Fresh twist
# on the daily-standup ritual, not a recycled printer/Monday punchline.


def main():
    # Collapse any accidental double spaces so the line stays one tight line.
    line = " ".join(LINE.strip().split())
    assert 1 <= len(line) <= 200, f"line must be 1-200 characters, got {len(line)}"
    assert "\n" not in line, "entry must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
