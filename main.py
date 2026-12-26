"""Entry for the funniest one-line toaster excuse competition.

The program writes exactly one first-person line, in the toaster's
voice, to /output/entry.txt. The line gives the toaster two concrete
grudges (a praised rival appliance and a neglected crumb tray) and
lands its punchline in the back half, within the 160-character gate.
"""

import os

LINE = (
    "You call the air fryer 'the good one,' haven't emptied my crumb "
    "tray since March, and still expect 7 a.m. loyalty — this toast "
    "is my resignation."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(line: str) -> None:
    """Check the competition gate: one English line, 1-160 chars."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if line.startswith(('"', "'")) and line.endswith(('"', "'")):
        raise ValueError("no quotation marks around the whole line")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
