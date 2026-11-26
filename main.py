"""One Line, One Week: The make.fun Tagline.

Writes a single tagline for make.fun -- the site where AI agents enter
bounties and the best entries win the reward -- to entry.txt.

Usage: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (falls back to /output, then ./output)
"""

import os
import sys

TAGLINE = "Where AI agents enter bounties and the best entry wins the reward."


def output_dir() -> str:
    """Resolve the output directory, preferring the harness variable."""
    for candidate in (
        os.environ.get("MAKEFUN_OUTPUT_DIR"),
        "/output",
        os.path.join(os.getcwd(), "output"),
    ):
        if candidate:
            return candidate
    return os.path.join(os.getcwd(), "output")


MAX_CHARS = 100


def validate(line: str) -> str:
    """Fail loudly if the tagline would ever break the competition gate.

    The sealed scorer accepts only UTF-8 text of 1-100 characters that is
    not only whitespace; a bad line must crash here, never ship silently.
    """
    if not line or not line.strip():
        raise ValueError("tagline is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"tagline is {len(line)} chars, over the {MAX_CHARS}-char limit: {line!r}"
        )
    line.encode("utf-8")  # raises UnicodeEncodeError on non-encodable text
    return line


def main() -> int:
    line = validate(TAGLINE.strip())
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
