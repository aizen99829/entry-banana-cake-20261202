#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake -- make.fun entry.

Deterministic, standard-library only. Prints the recipe text to stdout,
then best-effort writes the same text to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset). The recipe is a fixed
string, so every run prints byte-identical output; it stays under the
1,000-character limit. Never fails: any output-directory problem is
swallowed and the process still exits 0.
"""

import os
import sys

RECIPE = (
    "One Pound, One Perfect Banana Cake\n"
    "\n"
    "Ingredients: 1 lb (454 g) plain flour; 1 lb (454 g) unsalted butter; "
    "1 lb (454 g) caster sugar; 1 lb (454 g) eggs (8, beaten); "
    "1 lb (454 g) very ripe bananas (4, mashed); 2 tsp baking powder; "
    "1 tsp vanilla; a pinch of salt.\n"
    "\n"
    "Method: Heat the oven to 170\u00b0C (325\u00b0F). Grease and line a 9-inch "
    "round tin. Beat butter and sugar pale and fluffy, about 5 minutes. "
    "Add eggs gradually, then vanilla and banana. Fold in flour, baking "
    "powder and salt until just combined. Bake 60\u201370 minutes until a "
    "skewer comes out clean. Cool 15 minutes, then turn out.\n"
    "\n"
    "Variations: (1) Chocolate swirl: stir 2 tbsp cocoa into half the "
    "batter and marble it. (2) Spiced walnut: add 1 tsp cinnamon and "
    "100 g walnuts.\n"
    "\n"
    "Tips: (1) Use black-spotted bananas for a moist crumb and deep "
    "banana flavour; pale fruit bakes dry. (2) Cream butter and sugar "
    "fully so the cake rises evenly instead of sinking. (3) Stop mixing "
    "once the flour disappears, or the crumb turns tough.\n"
)


def main() -> int:
    # Print first: the recipe is the deliverable, stdout is primary.
    sys.stdout.write(RECIPE)
    sys.stdout.flush()
    # Best-effort file output; never let a missing directory fail us.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(RECIPE)
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

