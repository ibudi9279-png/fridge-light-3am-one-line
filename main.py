#!/usr/bin/env python3
"""Fridge-light one-liner for the make.fun 3 a.m. leftover bounty.

Candidate selection: about ten lines were drafted and the field's first
instincts (cold lasagna or tiramisu, 'just leveling the edge', blame the cat
or dog) were discarded. The winner layers a rare, named leftover (Ana's last
ube flan), an excuse you can hear mumbled mid-bite ('checking the caramel
set'), a blamee who is the food's own owner, and a last clause that turns
the blame into a worse consequence: Ana denies eating her own flan so hard
that Mum grounds her for lying. It uses 158 of the 160 characters.
"""

import os
import sys

LINE = (
    "3:14 a.m. I lit you eating Ana's last ube flan, whispering "
    "'checking the caramel set.' Blame Ana at breakfast — she'll deny "
    "it till Mum grounds her for lying."
)


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} characters, gate is 1-160")
    # Revision after first test: also guard the brief's required beats so a
    # future edit cannot silently drop the excuse or the breakfast blame.
    for beat in ("whispering '", "Blame ", "at breakfast"):
        if beat not in line:
            raise ValueError(f"line is missing required beat {beat!r}")


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"gate check failed: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
