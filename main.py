"""Madam Moiselle Perfume - DIY recipe generator (v3b).

Writes one short DIY recipe for making Madam Moiselle perfume at home,
an original 'inspired by' recreation from the public scent notes, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Standard library only. No network access. Deterministic output.
"""

import os
import sys

RECIPE = (
    "10ml jojoba: top 4 orange,2 mandarin,2 bergamot,1 orange blossom; "
    "heart 3 rose,2 jasmine,2 ylang,1 mimosa; "
    "base 3 patchouli,2 white musk,2 vanilla,1 vetiver,1 tonka,1 opoponax; "
    "macerate 4 weeks, shake daily; patch-test; "
    "smells like hot orange peel on a sun-warmed stone."
)

# All 14 public notes that must appear in the recipe.
NOTES = (
    "orange",
    "mandarin",
    "bergamot",
    "orange blossom",
    "rose",
    "jasmine",
    "ylang",
    "mimosa",
    "patchouli",
    "white musk",
    "vanilla",
    "vetiver",
    "tonka",
    "opoponax",
)

MIN_CHARS = 1
MAX_CHARS = 280


def check_length(text):
    """Gate part 1: the recipe must be 1-280 characters."""
    length = len(text)
    if not (MIN_CHARS <= length <= MAX_CHARS):
        raise ValueError(
            "recipe length %d outside gate %d-%d" % (length, MIN_CHARS, MAX_CHARS)
        )
    return length


def check_notes(text):
    """Gate part 2: all 14 public scent notes must appear."""
    lowered = text.lower()
    missing = [note for note in NOTES if note not in lowered]
    if missing:
        raise ValueError("missing scent notes: %s" % ", ".join(missing))
    return len(NOTES)


def validate(text):
    """Check the gate: 1-280 characters and all 14 notes present."""
    length = check_length(text)
    check_notes(text)
    return length


def main():
    length = validate(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    print("wrote %s (%d characters)" % (path, length))
    return 0


if __name__ == "__main__":
    sys.exit(main())
