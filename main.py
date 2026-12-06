"""make.fun entry: One Emoji for the Market Today.

Writes exactly one emoji, and nothing else, to /output/entry.txt
(or MAKEFUN_OUTPUT_DIR). Today is a Sunday, so the market is asleep.
Deterministic, Python standard library only.
"""

import os

LINE = "\U0001F634"  # 😴 the market is asleep: it is Sunday

MAX_CHARS = 280


def main():
    # This bounty wants exactly one emoji and nothing else: one
    # character, no words, no trailing newline, no extra whitespace.
    if len(LINE) != 1 or LINE.isspace():
        raise ValueError("entry must be exactly one emoji character")
    if not LINE.strip():
        raise ValueError("entry line is empty")
    if len(LINE) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(LINE)} characters (max {MAX_CHARS})"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    # Verify what was written, so a silent short write cannot slip through.
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != LINE:
            raise ValueError("entry file does not match the entry line")


if __name__ == "__main__":
    main()
