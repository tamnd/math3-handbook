"""D3, Chapter 7, fig:lcol-theta. Lists of size 2 on K_{2,4} and on θ(2,2,4).

Panel (a): K_{2,4} with x = {1,2}, y = {3,4} and the four middle lists {1,3}, {1,4}, {2,3}, {2,4}; every choice of
colors for x and y uses up the list of one middle vertex. Panel (b): θ(2,2,4), the vertices x and y joined by the
paths x a y, x b y and x p1 p2 p3 y, with lists and a coloring from them. The method: the program checks that the
lists of (a) admit no coloring, that θ(2,2,4) has a coloring from every choice of lists of size 2 from the colors
1, 2, 3, 4, and that the coloring drawn in (b) is proper.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge  # noqa: E402
from lcolkit import choosable, dot, list_coloring, lst, proper_list  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

MID = ["m1", "m2", "m3", "m4"]
K24 = [(x, m) for x in ("x", "y") for m in MID]
L24 = {"x": (1, 2), "y": (3, 4), "m1": (1, 3), "m2": (1, 4), "m3": (2, 3), "m4": (2, 4)}
assert list_coloring(K24, L24) is None
P24 = {"x": (-1.1, 0.0), "y": (1.1, 0.0)} | {m: (0.0, 1.1 - 0.72 * i) for i, m in enumerate(MID)}

TH = [("x", "a"), ("a", "y"), ("x", "b"), ("b", "y"), ("x", "p1"), ("p1", "p2"), ("p2", "p3"), ("p3", "y")]
VS = ["x", "y", "a", "b", "p1", "p2", "p3"]
assert choosable(TH, VS, 2, 4)
LTH = {"x": (1, 2), "y": (3, 4), "a": (1, 3), "b": (2, 4), "p1": (1, 4), "p2": (2, 4), "p3": (3, 4)}
CTH = list_coloring(TH, LTH)
assert CTH is not None and proper_list(TH, LTH, CTH)
PTH = {"x": (-1.0, 0.0), "y": (1.0, 0.0), "a": (0.0, 1.0), "b": (0.0, 0.35), "p1": (-0.6, -0.65),
       "p2": (0.0, -0.9), "p3": (0.6, -0.65)}
LPOS = {"x": "left", "y": "right", "a": "above", "b": "above", "p1": "below left", "p2": "below",
        "p3": "below right"}

ALT = ("Two panels. (a) Two dots x and y at the left and right, each joined to four dots in a column between them. "
       "x has the list {1,2} and y the list {3,4}; the middle dots have {1,3}, {1,4}, {2,3}, {2,4}. (b) Two dots x and "
       "y joined by two paths of two edges and one path of four edges, each dot with a list of two colors; the "
       "chosen colors are in bold and fill the dots.")


@figure("d3-lcol-theta", size=(WIDE, 1.95), panels=2, alt=ALT)
def theta(a, b):
    for u, v in K24:
        edge(a, P24[u], P24[v])
    for v, p in P24.items():
        dot(a, p, label=lst(L24[v]), pos={"x": "left", "y": "right", MID[-1]: "below"}.get(v, "above"))
    for u, v in TH:
        edge(b, PTH[u], PTH[v])
    for v, p in PTH.items():
        dot(b, p, CTH[v], lst(LTH[v], CTH[v]), pos=LPOS[v])
    a.caption = r"$K_{2,4}$: no coloring"
    b.caption = r"$\theta_{2,2,4}$ and a coloring"
