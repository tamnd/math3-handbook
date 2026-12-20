"""D3, Chapter 3, fig:fctr-gadget. Tutte's gadget for one vertex v of degree 4 with f(v) = 2.

Left: v with its four edges e_1, ..., e_4. Right: v becomes four outer vertices, one at the end of each edge, and
4 - 2 = 2 inner vertices joined to all four. The method: the program checks that in the drawn perfect matching of
the gadget the inner vertices take two outer vertices, and that the other two leave by their edges, so that v keeps
exactly f(v) = 2 of its edges.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

DEG, F = 4, 2
INNER = [f"i_{k + 1}" for k in range(DEG - F)]
OUTER = [f"o_{k + 1}" for k in range(DEG)]
GADGET = [(i, o) for i in INNER for o in OUTER]
M = [("i_1", "o_1"), ("i_2", "o_3")]
KEPT = [o for o in OUTER if all(o != b for _, b in M)]
assert len(M) == len(INNER) and len({b for _, b in M}) == len(M) and len(KEPT) == F

LEFT = {"v": (-2.4, 0.0)}
ENDS = {k: (-2.4 + 0.9 * dx, 0.9 * dy) for k, (dx, dy) in enumerate([(-1, 1), (1, 1), (-1, -1), (1, -1)])}
OPOS = {f"o_{k + 1}": (0.6 * dx, 0.55 * dy) for k, (dx, dy) in enumerate([(-1, 1), (1, 1), (-1, -1), (1, -1)])}
OENDS = {f"o_{k + 1}": (1.25 * dx, 1.05 * dy) for k, (dx, dy) in enumerate([(-1, 1), (1, 1), (-1, -1), (1, -1)])}
IPOS = {"i_1": (-0.3, 0.0), "i_2": (0.3, 0.0)}

ALT = ("Left: a dot v with four lines e1 to e4 leaving it to the four corners. Right: four outer dots o1 to o4, each "
       "with its own line leaving to a corner, and two inner dots i1 and i2 in the middle, each joined to all four "
       "outer dots. Thick lines: i1 to o1, i2 to o3, and the outside lines of o2 and o4.")


@figure("d3-fctr-gadget", size=(WIDE * 0.6, 1.6), alt=ALT)
def gadget(c):
    for k, p in ENDS.items():
        edge(c, LEFT["v"], p, width=style.CURVE * 1.6 if f"o_{k + 1}" in KEPT else style.VECTOR,
             color="ink" if f"o_{k + 1}" in KEPT else "muted")
        c.label(((LEFT["v"][0] + p[0]) / 2, (LEFT["v"][1] + p[1]) / 2), f"e_{k + 1}", pos="above")
    c.point(LEFT["v"], "v", pos="below", r=2.4)
    for i, o in GADGET:
        thick = (i, o) in M
        edge(c, IPOS[i], OPOS[o], color="accent" if thick else "muted",
             width=style.CURVE * 1.6 if thick else style.VECTOR)
    for o in OUTER:
        edge(c, OPOS[o], OENDS[o], width=style.CURVE * 1.6 if o in KEPT else style.VECTOR,
             color="ink" if o in KEPT else "muted")
        c.point(OPOS[o], o, pos="above" if OPOS[o][1] > 0 else "below", r=2.4)
    for i, p in IPOS.items():
        c.point(p, i, pos="left" if i == "i_1" else "right", r=2.4, hollow=True)
