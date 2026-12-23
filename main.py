#!/usr/bin/env python3
"""Santal 33-inspired beginner DIY perfume recipe: ingredient grams for a 100g batch, kitchen steps, maceration time, patch-test warning."""
"""Santal 33 at the Kitchen Table: a beginner DIY perfume recipe."""

import os

RECIPE = """\
SANTAL 33 — KITCHEN TABLE PERFUME
A beginner recipe inspired by Le Labo Santal 33. Makes 100 g batch.

INGREDIENTS (grams):
Sandalwood base: Sandalwood EO 25 | Cedarwood EO 18
Leather body: Amber-labdanum accord 14
Iris-violet heart: Iris absolute 10 | Violet leaf abs 6
Top note: Cardamom EO 3 | Ambroxan in ethanol soln 8
Base fixers: Papyrus abs 3 | Vetiver EO 1
Carrier: Jojoba carrier oil 12
TOTAL = 100

PREPARATION (first-time maker):
1. In glass vial add essential oils by volatility: cardamom, then ambroxan soln, sandalwood + cedarwood and leather accord; swirl after each.
2. Add Iris absolute, violet leaf abs and papyrus; blend well.
3. Pour Jojoba to dilute; close tight, warm between palms 30s.
4. Cool dark storage 14 days; shake every other day until notes marry fully.

Curing: min 14-day maceration before use.

PATCH TEST: Apply pea-sized drop to inner wrist, wait 24h. No redness or irritation = safe wider skin contact."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
