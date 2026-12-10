#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Stdlib-only, deterministic entry for make.fun competition
u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.
Writes the DIY recipe text to /output/entry.txt.
"""

import os

RECIPE = """Baccarat Rouge 540 - Home Recipe
An original inspired-by blend from the public notes, not the commercial formula.

CONCENTRATE (10 ml, makes 50 ml EDP at 20%): amberwood (cedarwood oil) 2.5 ml; ambroxan 10% in DPG 2.0 ml for the ambergris heart; fir balsam absolute 1.0 ml; saffron 3% infusion 1.5 ml; jasmine sambac absolute 1.0 ml; cedarwood Atlas 0.8 ml; sugar-cane absolute (or ethyl maltol) 0.7 ml; oakmoss absolute 1% in DPG 0.5 ml. Buy from Perfumer's Apprentice or Pell Wall.

BLEND: add in this order - ambroxan, amberwood, cedar, fir balsam, oakmoss, sugar, jasmine, saffron last. Swirl; rest 10 min.

DILUTE: add 40 ml perfumer's alcohol to the 10 ml concentrate = 50 ml at 20%.

MACERATE: 4-6 weeks, cool and dark; shake weekly. Ready when the alcohol edge is gone and it smells round, sweet-ambery, woody.

WEAR: patch-test inner arm 24 h first. 2 sprays on pulse points; lasts 8+ h. Alcohol is flammable - keep from flame. Store cool, dark, upright; use within 12 months."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
