"""D3, Chapter 5, fig:vcol-hajos. The Hajós join of two copies of K4 is the Moser spindle.

Panel (a): two copies of K4, one on x, y1, a, b and one on x, y2, c, d, drawn so that they share the vertex x; the
edges x y1 and x y2 are dashed, for they are removed. Panel (b): the result, with the new edge y1 y2. The method: the
program builds the join, checks that it has 7 vertices and 11 edges, that it has chromatic number 4, and that
removing any edge makes it 3-colorable, by trying all colorings.
"""

import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

V = ["x", "a", "b", "y1", "c", "d", "y2"]
K1 = list(itertools.combinations(["x", "a", "b", "y1"], 2))
K2 = list(itertools.combinations(["x", "c", "d", "y2"], 2))
GONE = [("x", "y1"), ("x", "y2")]
JOIN = [e for e in K1 + K2 if e not in GONE] + [("y1", "y2")]


def colorable(edges, k):
    return any(all(c[V.index(u)] != c[V.index(v)] for u, v in edges) for c in itertools.product(range(k), repeat=7))


assert len(JOIN) == 11 and not colorable(JOIN, 3) and colorable(JOIN, 4)
assert all(colorable([f for f in JOIN if f != e], 3) for e in JOIN)

# A plane drawing: x at the bottom, the triangles x a b and a b y1 on the left, their mirror images on the right.
POS = {"x": (0.0, 0.0), "a": (-1.1, 0.7), "b": (-0.15, 0.9), "y1": (-1.0, 1.9)}
POS.update({w: (-POS[v][0], POS[v][1]) for v, w in zip(["a", "b", "y1"], ["d", "c", "y2"])})
LAB = {"x": "x", "a": "a", "b": "b", "y1": "y_1", "c": "c", "d": "d", "y2": "y_2"}
LPOS = {"x": "below", "a": "left", "b": "below left", "y1": "above left", "c": "below right", "d": "right",
        "y2": "above right"}

ALT = ("Two panels. (a) Two copies of K4 that share the bottom vertex x: on the left x, a, b, y1 and on the right x, "
       "c, d, y2; the edges from x up to y1 and to y2 are dashed. (b) The same drawing without the dashed edges and "
       "with a new thick edge joining y1 and y2 at the top: the Moser spindle.")


@figure("d3-vcol-hajos", size=(WIDE, 2.2), panels=2, alt=ALT)
def hajos(a, b):
    for c in (a, b):
        for u, v in K1 + K2:
            if (u, v) in GONE:
                if c is a:
                    edge(c, POS[u], POS[v], color="muted", width=style.CTRL, dash="dashed")
            else:
                edge(c, POS[u], POS[v])
        for v, p in POS.items():
            c.point(p, LAB[v], pos=LPOS[v], r=2.4)
    edge(b, POS["y1"], POS["y2"], color="accent", width=style.CURVE + 0.3)
    a.caption = r"two copies of $K_4$"
    b.caption = "the Hajós join"
