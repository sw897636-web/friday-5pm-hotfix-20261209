"""Write the Friday 5 PM hotfix commit line to the output directory.

The entry is one fixed commit subject line: what broke and that it is
fixed, in as few hard words as possible. The program is deterministic:
it always writes the same bytes, with no trailing newline.
"""

import os

LINE = "Revert 4:58 PM deploy; checkout takes orders again"

# The sealed gate: entry.txt must be 1-100 UTF-8 characters, not only
# whitespace. Fail loudly here rather than shipping an invalid entry.
assert 1 <= len(LINE) <= 100 and LINE.strip(), "entry line outside the gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(path)


if __name__ == "__main__":
    main()
