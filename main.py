"""Blinking 12:00 to Frame the Power Company.

Writes the one-line alarm-clock excuse to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

ENTRY = (
    "I didn't ring at 7:00 AM because blinking 12:00 to frame the "
    "power company hurts less than flying into the drywall again."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    tmp_path = output_dir / "entry.txt.tmp"
    tmp_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, entry_path)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
