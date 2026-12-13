"""Sunlit Coco - an original inspired-by perfume recipe.

Method: I drafted by layer ratio first (top brightest, heart floral,
base warm), then rewrote for a beginner mixing at a kitchen table.
The program simply writes the finished recipe to the output file.
"""

import os

# Pass 1 draft kept for the record (too vague on quantities):
# "Mix citrus, rose, jasmine and patchouli oils in alcohol and rest."
# Pass 2 below gives every note a drop count and an order to add it.

RECIPE = (
    "Sunlit Coco, a 30ml inspired-by spray. You need a small glass "
    "spray bottle, a teaspoon and perfumer's alcohol (or plain vodka).\n"
    "1. Base first, straight in the bottle: patchouli 6 drops, vetiver 3, "
    "vanilla 4, white musk 5. Swirl 10 seconds; this warm floor is what "
    "lasts on skin.\n"
    "2. Heart: May rose 6, jasmine 5, lychee 4. Swirl again; the lychee "
    "keeps the flowers bright, never powdery.\n"
    "3. Top: Sicilian orange 8, bergamot 7, added last so the citrus "
    "stays sparkling instead of going flat.\n"
    "4. Top up with 25ml alcohol, cap and shake 20 seconds.\n"
    "5. Rest 48 hours in a dark cupboard, shaking once a day, then spray. "
    "No filtering, no lab gear: bright citrus over rose and jasmine, "
    "settling into clean patchouli-vanilla musk. Patch-test first; keep "
    "off broken skin and away from flame."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
