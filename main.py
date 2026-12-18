"""The smart fridge files its 2 AM report.

One sentence is the whole entry. This script's only job is to place
that sentence, unchanged, where the grader reads it — deterministically,
with no clock, randomness, or network involved in the output.
"""

import os
from pathlib import Path


REPORT = (
    "2 AM update: fourth opening, same cold glow, and the leftover "
    "chicken has now seen more of him than his pillow has."
)


def report_path() -> Path:
    """Destination file; folder overridable for local testing."""
    base = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return base / "entry.txt"


def main() -> None:
    assert 1 <= len(REPORT) <= 180  # gate: at most 180 characters
    destination = report_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    # UTF-8 without a trailing newline keeps the length gate honest.
    destination.write_text(REPORT, encoding="utf-8")
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()
