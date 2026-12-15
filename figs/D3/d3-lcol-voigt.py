"""D3, Chapter 7, fig:lcol-voigt. Gutner's gadget for a planar graph that is not 4-choosable.

The gadget has the vertices u, v, w, x1, x2, x3, y1, y2, y3, with the triangles x1 x2 x3 and y1 y2 y3. The lists
use two colors a, b and the colors 1 to 6. The method: the program checks that the drawing is plane (no two edges
cross), that with u = a and v = b the gadget has no coloring from its lists, that it has one with u = b and v = a, and
that with u = a, v = b, w = 1 the vertices x1, x2, x3 keep only the colors 3 and 4.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge  # noqa: E402
from lcolkit import dot, list_coloring, neighbours  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

POS = {"u": (0.0, 1.35), "v": (0.0, -1.35), "w": (0.0, 0.0), "x2": (-2.3, 0.0), "y2": (2.3, 0.0),
       "x1": (-1.2, 0.36), "x3": (-1.2, -0.36), "y1": (1.2, 0.36), "y3": (1.2, -0.36)}
EDGES = [("x1", "x2"), ("x2", "x3"), ("x1", "x3"), ("y1", "y2"), ("y2", "y3"), ("y1", "y3"),
         ("w", "x1"), ("w", "x3"), ("w", "y1"), ("w", "y3"), ("w", "u"), ("w", "v"),
         ("u", "x1"), ("u", "x2"), ("u", "y1"), ("u", "y2"), ("v", "x2"), ("v", "x3"), ("v", "y2"), ("v", "y3")]
A, B = 11, 12
L = {"w": (A, B, 1, 2), "x1": (A, 1, 3, 4), "x2": (A, B, 3, 4), "x3": (B, 1, 3, 4), "y1": (A, 2, 5, 6),
     "y2": (A, B, 5, 6), "y3": (B, 2, 5, 6)}


def cross(p, q, r, s):
    def o(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return o(p, q, r) * o(p, q, s) < 0 and o(r, s, p) * o(r, s, q) < 0


assert not any(cross(POS[e[0]], POS[e[1]], POS[f[0]], POS[f[1]]) for e in EDGES for f in EDGES if not set(e) & set(f))
assert list_coloring(EDGES, L | {"u": (A,), "v": (B,)}) is None
assert list_coloring(EDGES, L | {"u": (B,), "v": (A,)}) is not None
NB = neighbours(EDGES)
FIXED = {"u": A, "v": B, "w": 1}
LEFT = {x: tuple(y for y in L[x] if all(FIXED.get(n) != y for n in NB[x])) for x in ("x1", "x2", "x3")}
assert all(s == (3, 4) for s in LEFT.values())
assert all(set(L[y]) - {A, B, 2} == {5, 6} for y in ("y1", "y2", "y3"))


def text(colors):
    return r"\{" + ",".join({A: "a", B: "b"}.get(x, str(x)) for x in colors) + r"\}"


LPOS = {"u": "above", "v": "below", "w": "below", "x2": "left", "y2": "right", "x1": "above",
        "x3": "below", "y1": "above", "y3": "below"}
NAME = {"u": "u", "v": "v", "w": "w", "x1": "x_1", "x2": "x_2", "x3": "x_3", "y1": "y_1", "y2": "y_2", "y3": "y_3"}

ALT = ("A plane graph with nine dots: u at the top, v at the bottom, w in the center, x2 at the far left and y2 at the "
       "far right, with x1 and x3 between x2 and w, and y1 and y3 between w and y2. The triangles x1 x2 x3 and "
       "y1 y2 y3 are drawn thick. The lists are w {a,b,1,2}, x1 {a,1,3,4}, x2 {a,b,3,4}, x3 {b,1,3,4}, "
       "y1 {a,2,5,6}, y2 {a,b,5,6} and y3 {b,2,5,6}.")


@figure("d3-lcol-voigt", size=(4.6, 1.75), alt=ALT)
def voigt(c):
    tri = [{"x1", "x2"}, {"x2", "x3"}, {"x1", "x3"}, {"y1", "y2"}, {"y2", "y3"}, {"y1", "y3"}]
    for u, v in EDGES:
        thick = {u, v} in tri
        edge(c, POS[u], POS[v], color="ink" if thick else "muted", width=style.VECTOR * (1.8 if thick else 1.0))
    for v, p in POS.items():
        dot(c, p)
        lab = NAME[v] + (r"\ " + text(L[v]) if v in L else "")
        c.label(p, lab, pos=LPOS[v], size="small", halo=True, gap=4.0)
