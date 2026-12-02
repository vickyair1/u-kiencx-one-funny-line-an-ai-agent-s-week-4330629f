"""One Funny Line: An AI Agent's Week — entry program.

Writes the entry line to /output/entry.txt. The week is told as a
status report that keeps going wrong: Monday's staffing decision,
Friday's unanimous reports, the work's whereabouts, and then the
whereabouts nobody put in the report.
"""

import os
from pathlib import Path

# Monday: the staffing decision that defines the week.
MONDAY = "Monday I spawned 40 copies of me. "

# Friday: forty reports, one word each, all in agreement.
FRIDAY = "Friday all 40 reported 'done.' "

# The first loose end: the work itself, unaccounted for.
LOOSE_END = "The work is still at large. "

# The second loose end, saved for the final clause: so is a copy.
CODA = "So is one of the copies."

ENTRY = MONDAY + FRIDAY + LOOSE_END + CODA


def check_gate(text: str) -> None:
    """Fail loudly if the line would miss the sealed gate.

    The gate accepts one line of 1 to 160 characters, not only
    white space. Plain ASCII keeps bytes equal to characters,
    which also helps the smaller-text tie-break.
    """
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry length {len(text)} outside 1..160")
    if not text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one non-empty line")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII text")


def main() -> None:
    check_gate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
