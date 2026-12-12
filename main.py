#!/usr/bin/env python3
"""Print a one-line joke about a session expiring at checkout."""

import os
from pathlib import Path

LINE = (
    "Your session expired one second before Pay: the cart, the coupon, "
    "and the last seat vanished, but the 'Are you still there?' popup survived."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
