"""Entry program: one donut recipe, written to entry.txt.

V2 is a different donut altogether: a buttermilk cake donut with
lemon zest and nutmeg, chilled so it cuts cleanly, fried at 180C
in small batches, and dipped in a lemon glaze built on brown
butter. No proofing, so a beginner can make it tonight. Writes
the fixed recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt); identical bytes on every run, standard
library only, no network, reads nothing outside the repository.
"""

import os

RECIPE = """Brown-butter lemon cake donuts (makes 12). Dough: 400g plain flour, 150g sugar, 2 tsp baking powder, 1/2 tsp salt, 1/2 tsp nutmeg, zest of 1 lemon, 180ml buttermilk, 2 eggs, 60g melted butter, 1 tsp vanilla. Glaze: 200g icing sugar, 40ml lemon juice, 30g brown butter, pinch of salt.
1. Whisk flour, sugar, baking powder, salt, nutmeg, zest. Whisk buttermilk, eggs, butter, vanilla; stir into dry until just combined, a few lumps fine.
2. Chill dough 30 min; it firms up and cuts cleanly.
3. Roll on floured bench 1.5cm thick; cut 8cm rings, 3cm holes. Re-roll scraps once.
4. Heat 1 litre neutral oil to 180°C (a scrap should sizzle and float at once). Fry 4 at a time, 1 min per side, deep golden. Drain on rack 5 min.
5. Brown the 30g butter until nutty; whisk with icing sugar, lemon juice, salt. Dip warm donuts; set 10 min. Best within the hour."""


def main() -> None:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
