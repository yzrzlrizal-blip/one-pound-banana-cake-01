#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes one complete classic banana cake recipe, built on one pound each
of flour, butter, sugar, eggs and very ripe bananas, to /output/entry.txt
(1-1000 chars, UTF-8). Deterministic: no randomness, no network, no clock,
no environment input beyond the output directory.
"""

import os

ENTRY = (
    "One-Pound Banana Cake\n"
    "\n"
    "1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs "
    "(about 9, beaten), very ripe bananas (about 4, mashed). Plus 2 tsp "
    "baking powder, 1 tsp soda, 1 tsp vanilla, pinch of salt.\n"
    "\n"
    "1. Heat oven to 170°C (150°C fan); grease and line a 23 cm round tin.\n"
    "2. Beat butter and sugar 5 min until pale.\n"
    "3. Beat in eggs a little at a time, then vanilla.\n"
    "4. Fold in flour, baking powder, soda, salt, then banana; stop when "
    "no flour shows.\n"
    "5. Bake 60–70 min until golden; a skewer comes out clean and the top "
    "springs back.\n"
    "6. Cool 10 min in the tin, then turn onto a rack.\n"
    "\n"
    "Buttery tender crumb, caramelised-banana aroma, every slice tasting "
    "of banana.\n"
    "\n"
    "Variations: (1) Fold in 100 g dark chocolate chips with the banana. "
    "(2) Add 1 tsp cinnamon and 80 g chopped walnuts.\n"
    "\n"
    "Tips: (1) Use blackened bananas — under-ripe ones bake dry and "
    "bland. (2) Do not open the oven before 50 min, or the cake sinks. "
    "(3) Take it out when the skewer is clean; every extra minute "
    "dries it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
