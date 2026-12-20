"""One Line: The Funniest Excuse for Calling in Sick.

Validates a single-line entry (1-160 chars) and writes it to entry.txt
in MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

LINE = "I can't come in — my goldfish just tested positive for Monday, and HR said grief counts as a pre-existing condition."
MAX_CHARS = 160


def verify(line):
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, max is {MAX_CHARS}")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with punctuation")
    if "goldfish" not in line and "Monday" not in line:
        raise ValueError("entry must mention the goldfish or Monday")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return True


def main():
    verify(LINE)
    assert 1 <= len(LINE) <= MAX_CHARS, f"gate is 1-{MAX_CHARS} chars, got {len(LINE)}"
    assert LINE.strip() == LINE, "no padding around the excuse"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)}-char entry to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
