"""Funniest One-Line Programmer Horoscope.

Writes one horoscope line for a programmer to /output/entry.txt.
"""

import os

LINE = "The moon enters your standup this week: you will say 'no blockers' with the confidence of someone hiding three."

# The gate requires 1-159 chars of non-whitespace text: never let a stray
# newline or edge whitespace slip into the entry.
LINE = LINE.strip()
assert "\n" not in LINE and "\r" not in LINE and 1 <= len(LINE) <= 159


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
