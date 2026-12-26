#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse (make.fun).

Writes one line -- the excuse a phone battery gives for dying at
12 percent -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The line, 121 characters, one sentence:

    I didn't die at 12%; I quit after you spent the other 88%
    filming three takes of your lunch in 4K and calling it content.

The turn is the reframe (not death, resignation), the arithmetic makes
the owner the culprit, "three takes" gives the waste a specific,
recognisable picture, and the last word does the damage.

Python 3, standard library only, no network, no input read.
"""

import os
import sys

MAX_CHARS = 140

LINE = (
    "I didn't die at 12%; I quit after you spent the other 88% "
    "filming three takes of your lunch in 4K and calling it content."
)


def validate_line(text: str) -> str:
    """Enforce the competition gate: UTF-8 text of 1-140 characters,
    not only white space, a single line and one finished sentence.
    Raises ValueError on any violation so the program fails loudly
    instead of writing an invalid entry."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text or text != text.strip():
        raise ValueError("entry must have no stray or double spaces")
    lowered = text.lower()
    if "http" in lowered or "www." in lowered or "@" in text:
        raise ValueError("entry must carry no links or account names")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one finished sentence")
    if "!" in text or "?" in text:
        raise ValueError("entry must be exactly one finished sentence")
    # The joke's arithmetic is load-bearing: 12 + 88 must both be there.
    if "12%" not in text or "88%" not in text:
        raise ValueError("entry must be about dying at 12 percent")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def write_entry(text: str) -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, target)
    # The grader reads outputs as another user: make the final file
    # world-readable regardless of the process umask.
    os.chmod(target, 0o644)
    with open(target, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == text, "read-back mismatch"
    return target


def main(argv: list[str]) -> int:
    text = validate_line(LINE.strip())
    if "--check" in argv:
        print(f"ok: {len(text)} chars (gate 1-{MAX_CHARS}), one line")
        print(text)
        return 0
    target = write_entry(text)
    print(f"wrote {len(text)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
