"""The Microwave's Best Excuse.

Writes one line: the excuse the microwave offers when the food comes
out cold but the plate has been turning the whole time.
"""

import os
import sys

LINE = "I spun your plate for two full minutes and the soup is still cold \u2014 I do the spinning, the soup does the warming."


def main() -> int:
    if not 1 <= len(LINE) <= 280:
        print(f"entry out of gate: {len(LINE)} chars", file=sys.stderr)
        return 1
    if LINE.strip() != LINE or "\n" in LINE:
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read-back round-trip check: what is on disk must be the line, exactly.
    with open(path, "r", encoding="utf-8") as f:
        if f.read().strip() != LINE:
            print("round-trip check failed", file=sys.stderr)
            return 1
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
