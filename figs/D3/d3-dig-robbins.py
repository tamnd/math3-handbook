"""D3, Chapter 9, fig:dig-robbins. A strong orientation built ear by ear, as in the proof of Robbins's theorem.

P0 is the cycle s -> a -> b -> t -> s. The ear P1 is the path a -> x -> y -> b, whose ends a and b lie on P0. The
closed ear P2 is the cycle c -> z -> w -> c at the vertex c = t of P0. The method: the program checks that after each
ear the oriented part is strong, and that the underlying graph has no bridge (removing any edge keeps it connected).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from digkit import arc, dot, is_strong, reach  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

P0 = [("s", "a"), ("a", "b"), ("b", "c"), ("c", "s")]
P1 = [("a", "x"), ("x", "y"), ("y", "b")]
P2 = [("c", "z"), ("z", "w"), ("w", "c")]
PARTS = [P0, P1, P2]
done = []
for P in PARTS:
    done += P
    assert is_strong(done, sorted({v for e in done for v in e}))
V = sorted({v for e in done for v in e})
for e in done:
    rest = [f for f in done if f != e]
    und = rest + [(v, u) for u, v in rest]
    assert reach(und, V[0]) == set(V)
POS = {"s": (0.0, 0.0), "a": (1.0, 0.0), "b": (1.0, 1.0), "c": (0.0, 1.0),
       "x": (1.9, 0.1), "y": (1.9, 0.9), "z": (-0.7, 1.55), "w": (0.25, 1.85)}
COL = ["series1", "series2", "series3"]

ALT = ("Eight dots. A square s, a, b, c with arrows around it in one color. A second path in another color leaves a, "
       "goes right through two dots and comes back to b. A triangle in a third color starts and ends at c, the top "
       "left corner of the square, with arrows around it.")


@figure("d3-dig-robbins", size=(3.2, 2.1), alt=ALT)
def robbins(c):
    for k, P in enumerate(PARTS):
        for u, v in P:
            arc(c, POS[u], POS[v], color=COL[k], width=style.CURVE, gap=0.1)
    for v, p in POS.items():
        if v in "sabc":
            dot(c, p, label=v if v != "s" else None, pos={"a": "below", "b": "above right", "c": "left"}.get(v, "auto"))
        else:
            dot(c, p, 2 if v in "xy" else 3)
    c.label((0.5, 0.5), "P_0", pos="center", color="series1")
    c.label((2.05, 0.5), "P_1", pos="right", color="series2")
    c.label((-0.15, 1.47), "P_2", pos="center", color="series3")
