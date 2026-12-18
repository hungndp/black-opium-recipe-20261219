#!/usr/bin/env python3
"""Write the inspired-by Black Opium kitchen perfume recipe to entry.txt.

Gate: UTF-8 text of 1-1000 characters. The formula is one 30.00 g batch
at 18% concentrate: 5.40 g of fragrance materials (vanilla, patchouli
and cedar at the base; black coffee and jasmine in the heart; pear,
pink pepper and orange blossom on top) in 24.60 g of perfumer's
alcohol, with beginner mixing steps, 14-28 day maceration checkpoints,
and a 24-hour patch-test safety note.
"""

import os
from pathlib import Path

RECIPE = """Black Opium-inspired DIY perfume (not original): coffee-vanilla. 30.00g, 18% concentrate. 0.01g scale, bottle; ventilate, no flame.
Base: vanilla absolute 1.20g, patchouli oil 0.45g, cedar oil 0.45g. Heart: black coffee absolute 1.20g, jasmine absolute 0.60g. Top: pear accord 0.60g, pink pepper oil 0.30g, orange blossom absolute 0.60g. Perfumer's alcohol 24.60g; total 30.00g.
Mix: warm absolutes, tare beaker, weigh base>heart>top, never pour back. Add alcohol, shake 1min, bottle. Macerate dark/cool 14-28 days, shake 10s daily week 1, then weekly: day7 bite fades, day14 flowers merge, day28 drydown smooths. Blotter (dry 30s): pear/pink-pepper/orange-blossom top, coffee-jasmine heart, vanilla-patchouli-cedar drydown. One fix/batch: too sweet vanilla -0.10g/alcohol +0.10g; harsh pink pepper -0.05g/alcohol +0.05g.
Safety: patch-test inner arm 24h; use only if no redness/itch/sting. Avoid eyes/broken skin/sun; keep from children; supplier IFRA limit overrides. Store dark/cool <1yr."""
MAX_CHARS = 1000

# Every ingredient in grams, in recipe order (base, heart, top, alcohol).
INGREDIENT_GRAMS = [
    1.20, 0.45, 0.45,        # base: vanilla, patchouli, cedar
    1.20, 0.60,              # heart: black coffee, jasmine
    0.60, 0.30, 0.60,        # top: pear, pink pepper, orange blossom
    24.60,                   # perfumer's alcohol
]
REQUIRED_NOTES = [
    "black coffee", "vanilla", "jasmine", "orange blossom",
    "pear", "pink pepper", "patchouli", "cedar",
]


def check_recipe(text: str) -> None:
    """Raise unless the text passes the gate and the formula adds up."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"recipe is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("recipe is only white space")
    total = round(sum(INGREDIENT_GRAMS), 2)
    if total != 30.00:
        raise ValueError(f"ingredients sum to {total} g, expected 30.00 g")
    concentrate = round(sum(INGREDIENT_GRAMS[:-1]), 2)
    if concentrate != 5.40:
        raise ValueError(f"concentrate is {concentrate} g, expected 5.40 g")
    for note in REQUIRED_NOTES:
        if note not in text:
            raise ValueError(f"required note missing from recipe: {note}")
    for grams in INGREDIENT_GRAMS:
        if f"{grams:.2f}g" not in text:
            raise ValueError(f"amount {grams:.2f}g missing from recipe text")


def main() -> None:
    check_recipe(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    # Read back and re-check: a truncated write must fail here, not at
    # the sealed gate.
    written = target.read_text(encoding="utf-8")
    if written != RECIPE:
        raise RuntimeError("readback does not match the intended recipe")
    check_recipe(written)
    print(f"wrote {target} ({len(written)} chars, gate 1-{MAX_CHARS})")


if __name__ == "__main__":
    main()
