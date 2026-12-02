#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl -- V3 entry.

Writes one upgraded instant-noodle recipe to entry.txt in
$MAKEFUN_OUTPUT_DIR (or ./output). The angle: the broth is
reduced to a sticky glaze that coats the noodles instead of
drowning them -- sweet soy, honey and rice vinegar, tossed
with the noodles so every strand carries the flavour.
Stdlib only.
"""

import os

# The recipe, kept as one segment per sentence so the text
# stays a single line once joined.
SEGMENTS = [
    "Sticky broth-glaze noodles, one pack.",
    "Broth: 100 ml water, sachet, 1 tbsp soy, 1 tsp honey, "
    "1 tsp rice vinegar, reduced to a glaze.",
    "Protein: 80 g sliced chicken.",
    "Veg: 40 g shredded carrot, 1 spring onion.",
    "Egg: 1 egg, 6 min.",
    "Toppings: 1 tsp sesame, 1 tsp chilli crisp, spring onion.",
    "Min 0: boil 400 ml water, egg 6 min, ice bath, peel, halve.",
    "Min 2: chicken fried in 1 tsp oil, medium, 3 min.",
    "Min 3: noodles in, 3 min, drain, save 2 tbsp water.",
    "Min 6: broth in a pan, high, 2 min, till sticky; noodles in, "
    "toss 30 sec, loosen with the saved water.",
    "Bowl: glazed noodles, carrot, egg, sesame, chilli crisp, spring onion.",
    "Variation 1: veggie, swap chicken for 80 g mushrooms.",
    "Variation 2: citrus, swap honey for 1 tsp marmalade.",
    "Tip 1: watch the last minute, glaze turns to glue fast.",
    "Tip 2: toss constantly so the glaze coats every strand.",
    "Tip 3: serve at once, the glaze sets as it cools.",
]

# Every section the judge's brief requires the text to carry.
REQUIRED_MARKERS = (
    "Broth:", "Protein:", "Veg:", "Egg:", "Toppings:",
    "Variation 1", "Variation 2", "Tip 1", "Tip 2", "Tip 3",
)


def assemble_entry() -> str:
    """Join the segments into one single-line entry text."""
    return " ".join(part.strip() for part in SEGMENTS if part.strip())


def validate_entry(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not text or text.isspace():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} chars, gate needs 1-1000")
    missing = [m for m in REQUIRED_MARKERS if m not in text]
    if missing:
        raise ValueError(f"entry missing required sections: {missing}")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    entry = assemble_entry()
    validate_entry(entry)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(entry.encode("utf-8"))
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(entry)} chars")


if __name__ == "__main__":
    main()
