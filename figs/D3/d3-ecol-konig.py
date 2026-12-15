"""D3, Chapter 6, fig:ecol-konig. Kőnig's step: an alternating path frees a color at a vertex of a bipartite graph.

The top row u, p1, p3, s is one side and the bottom row q, v, p2, t the other. All edges but uv have colors 1, 2, 3.
Color 1 is free at u and color 2 at v. The path from v that uses the colors 1, 2, 1, ... is v p1 p2 p3 t. The method:
the program checks that the coloring is proper, finds the path, checks that it misses u, swaps colors 1 and 2 on it,
and checks that the result with uv in color 1 is a proper coloring with Δ = 3 colors.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import ecolor, edge, key, proper_edge  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

TOP, BOT = ["u", "p1", "p3", "s"], ["q", "v", "p2", "t"]
POS = {v: (1.0 * i, 0.9) for i, v in enumerate(TOP)} | {v: (1.0 * i, 0.0) for i, v in enumerate(BOT)}
LAB = {"u": "u", "p1": "p_1", "p3": "p_3", "s": "s", "q": "q", "v": "v", "p2": "p_2", "t": "t"}
BEFORE = {("u", "q"): 2, ("u", "t"): 3, ("v", "p1"): 1, ("v", "s"): 3, ("p1", "p2"): 2, ("p1", "q"): 3,
          ("p2", "p3"): 1, ("p3", "t"): 2}
assert proper_edge(BEFORE) and all((x in TOP) != (y in TOP) for x, y in BEFORE)


def at(col, v, x):
    return next((w for e, y in col.items() if y == x and v in e for w in e if w != v), None)


PATH, x = ["v"], 1
while (w := at(BEFORE, PATH[-1], x)) is not None:
    PATH, x = PATH + [w], 3 - x
assert PATH == ["v", "p1", "p2", "p3", "t"] and "u" not in PATH
PEDGES = {key((PATH[i], PATH[i + 1])) for i in range(len(PATH) - 1)}
AFTER = {e: (3 - x if any(key(e) == f for f in PEDGES) else x) for e, x in BEFORE.items()} | {("u", "v"): 1}
assert proper_edge(AFTER) and max(AFTER.values()) == 3

ALT = ("Two panels with the same eight dots, four on top (u, p1, p3, s) and four below (q, v, p2, t). (a) The edge "
       "uv is dashed grey, without a color, and the other edges have three colors; the path v, p1, p2, p3, t uses "
       "the first two colors in turn and is drawn thick. (b) The first two colors are swapped on that path, and uv "
       "now has the first color.")


@figure("d3-ecol-konig", size=(WIDE, 1.5), panels=2, alt=ALT)
def konig(a, b):
    for c, col in ((a, BEFORE), (b, AFTER)):
        if c is a:
            edge(c, POS["u"], POS["v"], color="muted", width=style.CTRL, dash="dashed")
        for (p, q), x in col.items():
            thick = key((p, q)) in {key(f) for f in PEDGES}
            ecolor(c, POS[p], POS[q], x, width=style.CURVE * (2.2 if thick else 1.1))
        for v, p in POS.items():
            c.point(p, LAB[v], pos="above" if v in TOP else "below", r=2.4)
    a.caption = "the path from $v$ in colors 1 and 2"
    b.caption = "after the swap, $uv$ gets color 1"
