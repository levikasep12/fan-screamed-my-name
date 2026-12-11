#!/usr/bin/env python3
"""Writes a dying laptop's funniest last line.

Deterministic, standard library only. The output directory comes from
MAKEFUN_OUTPUT_DIR when set, else /output, so two grader runs write
identical bytes.
"""

import os
from pathlib import Path

LINE = "My fan screamed my name as I flickered out. Tell him I heard every word."


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise SystemExit(f"line is {len(LINE)} characters, gate is 1-120")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
