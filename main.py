"""Write the Midnight Pantry Rescue recipe card to the entry file.

The competition gate accepts UTF-8 text of 1 to 1000 characters; the
brief asks for a structured card of 600 to 950 characters covering
ingredients, exact ratios, a step-by-step method and one pro tip.
This program holds that card, checks it against the brief, writes it
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set for a
local run), then reads it back to prove the bytes on disk are right.
"""

import os
import sys

CARD = """Midnight Peanut-Chili Noodles — 1 hungry person, 10 min, one pan

You need: 100g spaghetti/instant noodles; 3 Tbsp peanut butter;
2 Tbsp soy sauce; 1 Tbsp vinegar/lime; 2 tsp sugar/honey;
1-2 tsp chili crisp/flakes; 1 tsp garlic powder; 150g frozen peas.

1. Boil noodles in lightly salted water (soy brings salt); peas in
for last 2 min. Save 120ml hot noodle water before draining.
2. In your bowl, whisk peanut butter, soy, vinegar, sugar, chili,
garlic. Drizzle in 80ml hot water spoon by spoon, whisking, till
glossy and pourable like double cream.
3. Drain noodles into bowl, off heat; toss 30 sec till coated.
Rest 1 min. Top with extra chili/crushed peanuts, if any.

Pro tip: leave sauce slightly too loose — hot noodles drink it in
the rest and turn silky. Clumping? Add 1 Tbsp hot noodle water,
never cold: cold makes peanut sauce seize and taste flat.

Swap: tahini/any nut butter, same 3:2:1 ratio."""

MIN_CHARS = 600
MAX_CHARS = 950
GATE_MAX_CHARS = 1000


def check_card(text):
    """Fail loudly if the card drifts outside the brief."""
    problems = []
    if not text.strip():
        problems.append("card is blank")
    if len(text) < MIN_CHARS:
        problems.append(f"card is {len(text)} chars, brief wants {MIN_CHARS}+")
    if len(text) > MAX_CHARS:
        problems.append(f"card is {len(text)} chars, brief caps at {MAX_CHARS}")
    if len(text) > GATE_MAX_CHARS:
        problems.append(f"card exceeds the {GATE_MAX_CHARS}-char gate")
    if text.count("\n") < 6:
        problems.append("card must run across several lines")
    for needed in ("You need:", "1.", "2.", "3.", "Pro tip:"):
        if needed not in text:
            problems.append(f"card is missing {needed!r}")
    # The brief wants exact ratios a tired cook cannot misread, so the
    # card must keep its spoon measures and its water volumes.
    for measure in ("100g", "3 Tbsp", "2 Tbsp", "1 Tbsp", "2 tsp",
                    "120ml", "80ml"):
        if measure not in text:
            problems.append(f"card lost its exact measure {measure!r}")
    return problems


def output_path():
    """Grader reads /output/entry.txt; local runs may redirect the dir."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    problems = check_card(CARD)
    if problems:
        for problem in problems:
            print(f"recipe card check failed: {problem}", file=sys.stderr)
        return 1

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CARD)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != CARD:
        print("read-back mismatch: entry file differs from the card",
              file=sys.stderr)
        return 1

    print(f"wrote {len(CARD)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
