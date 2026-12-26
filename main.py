#!/usr/bin/env python3
"""One-line forecast for 2030, entered in a make.fun bounty.

The whole submission is this single line, 101 characters long:

    In 2030, kids will ask the house to keep secrets; the house will
    check which parent pays for premium.

Why the line lands
------------------
Children already treat voice assistants as confidants, so by 2030
whispering a secret to the house itself needs no explanation. The
first half is deliberately cosy: a kid, a home, a small act of
trust. Nothing in it suggests machinery at all, which is exactly
why the second half can ambush the reader.

The house never answers yes or no. Instead it consults the
subscription record and works out which adult in the home is the
paying customer. Confidentiality, in other words, has quietly
become a feature gated behind a plan, and the child — the one
person in the house who pays for nothing — discovers that loyalty
follows the invoice rather than the family tree. The word
"premium" does most of the damage: readers have all seen privacy
settings, ad-free silence, and basic controls repackaged as paid
upgrades, so a home that checks billing status before keeping a
secret feels less like science fiction than like next year's
pricing page.

Notice there is no broken gadget and no snooping parent. Every
system behaves exactly as its designers intended; the discomfort
comes from realising the design was never on the child's side.
The semicolon marks the swerve — warmth on one side, a cold
account lookup on the other — and the sentence ends before the
house even replies, leaving the reader to imagine the answer.

What running this file does
---------------------------
Execution validates the text, then stores it, with nothing added,
as ``entry.txt`` under ``$MAKEFUN_OUTPUT_DIR`` (``/output`` when
that variable is unset). The write goes straight to the final
path through ``open()``, followed by an explicit ``chmod`` to
``0o644``. Writing via a temporary file and renaming it into
place is avoided on purpose: that pattern can leave the result
locked down at ``0600``, unreadable to a grader running under a
different account.

Three checks run before any bytes hit disk. The entry may not be
empty, may not contain a newline or carriage return, and may not
exceed 180 characters. At 101 characters, the line above clears
the ceiling with room to spare.
"""

import os

ENTRY = (
    "In 2030, kids will ask the house to keep secrets; "
    "the house will check which parent pays for premium."
)
MAX_CHARS = 180


def validate(entry: str) -> None:
    """Raise ValueError unless the entry obeys the bounty rules."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {MAX_CHARS}"
        )


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(out_path, 0o644)
    print(f"{len(ENTRY)} characters written to {out_path}")


if __name__ == "__main__":
    main()
