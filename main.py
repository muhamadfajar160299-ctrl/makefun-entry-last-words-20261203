"""Last Words at One Percent.

Writes the single line a phone battery says at 1% before the screen
goes black to <MAKEFUN_OUTPUT_DIR>/entry.txt.
"""

import os

LINE = (
    "I clung to 1% for an hour out of pure spite — now I'm taking "
    "your unsaved notes with me."
)

MAX_CHARS = 200


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(f"line is {len(LINE)} chars, outside the 1-{MAX_CHARS} range")
    if not LINE.strip():
        raise SystemExit("line must not be only white space")
    if "\n" in LINE:
        raise SystemExit("line must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
