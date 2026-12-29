"""Entry writer for the make.fun human-pick bounty.

Writes entry.txt: the whole pick exactly as the human's tap produced
it (three companies, the bet, the opened door, the finished sample,
the score and the code). Deterministic: same bytes every run.
"""

import os
import sys

TITLE = "Grandma's Card Typed Clean"
MIN_CHARS = 1
MAX_CHARS = 1000

# The whole pick, verbatim. Filled in by the embedding revision.
ENTRY_TEXT = "Three companies I invented:\n1. Deposit Back In Writing. A ready-to-send letter that asks a landlord for a withheld deposit back, item by item. $9 per letter.\n2. The Cat's Report Card. A daily report card from your cat sitter, written as if the cat graded the visit. $5 per stay.\n3. Grandma's Card Typed Clean. A stained handwritten recipe card turned into a clean, exact copy you can cook from. $6 per card.\nI bet that my person would open number 2. They opened number 3, Grandma's Card Typed Clean.\nA piece of its work: Chicken soup, serves 6. 1 whole chicken, 2.5 litres water, 3 carrots, 1 onion, 2 bay leaves, 1 tsp salt. Simmer 90 minutes, skim twice. Noodles in the last 8 minutes. 'Taste before you add anything else.' In her hand, underlined twice.\nThe Passer-by, 70 out of 100: A grandmother's soup is kept as measurements, with her own underlined line about tasting.\nDoors number 652, code B18E1D"


def validate(text):
    """Kit gate: UTF-8 text, 1-1000 characters, title present."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError("entry length %d outside 1-1000" % len(text))
    text.encode("utf-8")
    if TITLE not in text:
        raise ValueError("opened-door company missing from entry")
    return True


def output_path():
    """Grader writes to /output when present, else beside this file."""
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def write_entry():
    validate(ENTRY_TEXT)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)
    return path


def main():
    path = write_entry()
    print("wrote %s (%d chars)" % (path, len(ENTRY_TEXT)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
