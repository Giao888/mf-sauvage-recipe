#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes one short inspired-by DIY recipe to /output/entry.txt. The sealed
scorer takes UTF-8 text of 1-1000 characters, not only white space. The
recipe below rebuilds the Dior Sauvage scent from its public notes --
Calabrian bergamot on top, Sichuan pepper, lavender and star anise in
the heart, ambroxan and vanilla at the base -- with measurable
proportions, mixing order, maceration time, dilution and safety notes.
Pepper CO2 is used instead of a pepper essential oil because it gives
the tingling spice without the harsh top-note bite, and the four-week
maceration is what lets the ambroxan round the sharp bergamot edge off.
"""

import os

RECIPE = (
    "Sauvage at Home -- inspired-by DIY (100 ml, ~14% eau de toilette).\n"
    "Oils: Calabrian bergamot 2.0 ml, Sichuan pepper CO2 0.4 ml, lavender "
    "1.2 ml, star anise 0.5 ml, ambroxan 0.6 g, vanilla absolute 0.8 ml; "
    "top up with perfumer's alcohol to 100 ml.\n"
    "Method: blend bergamot, pepper, lavender and anise first; stir in "
    "ambroxan and vanilla; add the alcohol, cap and shake hard.\n"
    "Macerate 4 weeks in a cool dark cupboard, shaking once a week, then "
    "chill-filter and bottle; rest the bottle 48 hours before first wear "
    "so the top notes settle.\n"
    "Dilution: the formula is already EDT strength; for a lighter mist, "
    "halve all oils and top up with alcohol.\n"
    "Safety: patch-test inside the arm and wait 24 hours; alcohol is "
    "flammable -- no flame, ventilate well; store dark, cool, labelled, "
    "out of children's reach."
)


def main():
    text = RECIPE
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry text must be 1-1000 characters")
    if not text.strip():
        raise ValueError("entry text must not be only white space")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
