"""make.fun entry: u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054

What Your Smart Fridge Judges You For at 2 AM

Reasoning: fridge reports to family group chat; fourth 2 AM opening + cold
glow up front, punchline last (leftover chicken vs pillow).

The entry text below is 115 characters, inside the 1-180 character gate for
/output/entry.txt (UTF-8).
"""

import os
from pathlib import Path

ENTRY = "2 AM update: fourth opening, same cold glow, and the leftover chicken has now seen more of him than his pillow has."


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    os.chmod(out_dir, 0o755)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY, encoding="utf-8")
    os.chmod(out_file, 0o644)


if __name__ == "__main__":
    main()
