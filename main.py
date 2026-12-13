"""Sunlit Coco - an original inspired-by perfume recipe.

Method: drafted by layer ratio first (top brightest, heart floral,
base warm), then revised after checking the balance: bergamot is
now specified FCF (sun-safe), patchouli is trimmed so it stays
clean rather than earthy, lychee is raised to lift the heart, and
the rest is lengthened with a paper-strip test before skin.
"""

import os

RECIPE = (
    "Sunlit Coco, a 30ml inspired-by spray. Use a glass spray bottle, "
    "pipettes and perfumer's alcohol (vodka works but smells weaker).\n"
    "1. Base first, in the bottle: patchouli 5 drops, vetiver 2, "
    "vanilla 4, white musk 6. Swirl 10 seconds; this clean warm floor "
    "is what lingers on skin.\n"
    "2. Heart: May rose 7, jasmine 5, lychee 5. Swirl again; extra "
    "lychee keeps the flowers juicy, never powdery.\n"
    "3. Top last: Sicilian orange 8, bergamot FCF 6, so citrus stays "
    "sparkling and sun-safe instead of going flat.\n"
    "4. Add 25ml alcohol, cap, shake 20 seconds. Rest 48 hours dark "
    "and cool, shaking daily; it smells rounder after a week.\n"
    "5. Test on a paper strip first, then one wrist. Bright citrus "
    "over rose-jasmine, settling into patchouli-vanilla musk. "
    "Patch-test; keep off broken skin, away from flame."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
