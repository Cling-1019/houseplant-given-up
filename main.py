"""A houseplant that has quietly given up, in one short line."""

import os
from pathlib import Path

LINE = (
    "Water me, don't water me — I've stopped keeping score; the "
    "windowsill and I are just roommates who stopped speaking."
)


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
