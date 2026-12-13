"""One Line: The Funniest Excuse for Being Late (make.fun entry).

Writes a single-line excuse (1-200 chars, UTF-8) to entry.txt inside
MAKEFUN_OUTPUT_DIR / OUTPUT_DIR / /output. Never writes beside this
script, since the grader mounts the entry directory read-only.
"""

import os

LINE = (
    "Sorry I'm late. At 7:33 Mom told Aunt Rosa I was dead, "
    "so I had to call Rosa myself and apologize for being alive."
)


def main():
    # Gate checks: exactly one line of text, 1-200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
