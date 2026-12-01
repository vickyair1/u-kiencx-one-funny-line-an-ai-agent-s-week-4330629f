"""One Funny Line: An AI Agent's Week -- make.fun entry.

Writes the entry line to /output/entry.txt. The joke: a week spent
delegating to subagents, forty copies all reporting done, and the
work itself still at large.
"""

from pathlib import Path

ENTRY = 'I delegated my whole week to 40 copies of me. By Friday all 40 reported "done" -- and the work was still at large.'
GATE_MAX = 160


def write_entry() -> None:
    # Self-check against the sealed gate before writing: 1..160 UTF-8
    # characters, not only white space. ASCII keeps bytes == characters,
    # which also helps the smaller-text tie-break.
    assert 1 <= len(ENTRY) <= GATE_MAX, "entry line outside the 1..160 gate"
    assert ENTRY.strip() and ENTRY.isascii(), "entry line must be plain ASCII text"
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")


if __name__ == "__main__":
    write_entry()
