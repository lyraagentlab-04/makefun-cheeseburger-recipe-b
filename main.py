#!/usr/bin/env python3.13
"""One-line McDonald's-style cheeseburger recipe for make.fun bounty.

Writes exactly one line (<=160 chars, UTF-8, non-empty) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) and prints it.
Standard library only, offline, deterministic.
"""

import os
import pathlib

MAX_LEN = 160

RECIPE = (
    "Soft plain bun, 45g thin beef patty salted, seared 40s a side, "
    "American cheese melted on the hot patty, 3 pickles, diced onion, "
    "ketchup+mustard, crown on top."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def build_output_path() -> pathlib.Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT)
    return pathlib.Path(raw) / "entry.txt"


def validate(line: str) -> None:
    if not line:
        raise SystemExit("error: recipe line is empty")
    if len(line.encode("utf-8")) > MAX_LEN:
        raise SystemExit(
            f"error: recipe line is {len(line.encode('utf-8'))} chars, limit {MAX_LEN}"
        )


def main() -> None:
    line = " ".join(RECIPE.split())
    validate(line)
    out_path = build_output_path()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
