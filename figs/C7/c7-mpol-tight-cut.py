"""C7, Chapter 6, fig:mpol-tight-cut. The prism with 1/3 on each edge, and the two graphs with one side shrunk.

The program checks the sums, the value 1 of the cut, and that the two thick matchings together are a perfect matching."""

from fractions import Fraction as Q

from mhb.figlib import WIDE, figure

EDGES = ["ab", "ac", "bc", "de", "df", "ef", "ad", "be", "cf"]
X = {e: Q(1, 3) for e in EDGES}
CUT = [e for e in EDGES if (e[0] in "abc") != (e[1] in "abc")]
assert all(sum(x for e, x in X.items() if v in e) == 1 for v in "abcdef") and sum(X[e] for e in CUT) == 1
LEFT = [e if e not in CUT else e[0] + "z" for e in EDGES if e[0] in "abc"]
RIGHT = [e if e not in CUT else e[1] + "y" for e in EDGES if e[1] in "def"]
assert len(LEFT) == len(RIGHT) == 6
M, N = ["az", "bc"], ["dy", "ef"]
assert set(M) <= set(LEFT) and set(N) <= set(RIGHT)
assert set("".join(M)) == set("abcz") and set("".join(N)) == set("defy")
assert sorted("ad" + "bc" + "ef") == list("abcdef")

TOP = {"a": (0.6, 1.0), "b": (0.6, -1.0), "c": (1.9, 0), "d": (5.8, 1.0), "e": (5.8, -1.0), "f": (4.5, 0)}
LOW = {"a": (0, 1.0), "b": (0, -1.0), "c": (1.1, 0), "z": (2.5, 0), "y": (3.9, 0), "f": (5.3, 0), "d": (6.4, 1.0), "e": (6.4, -1.0)}
SHIFT = -3.3
LOW = {v: (x, y + SHIFT) for v, (x, y) in LOW.items()}
POS = {"a": "left", "b": "left", "c": "above right", "d": "right", "e": "right", "f": "above left", "z": "below right", "y": "below left"}
ALT = ("Top: a triangle a, b, c and a triangle d, e, f, joined by the edges ad, be and cf. The label 1/3 is at the edges, and a vertical "
       "dashed line crosses the three edges between the triangles. Bottom left: the triangle a, b, c with three edges to a square vertex z. "
       "The edges az and bc are thick. Bottom right: the triangle d, e, f with three edges to a square vertex y. The edges dy and ef are "
       "thick.")


@figure("c7-mpol-tight-cut", size=(WIDE, 3.1), alt=ALT)
def tight(c):
    c.view(-0.6, 7.0, -4.75, 1.4)
    for e in EDGES:
        c.segment(TOP[e[0]], TOP[e[1]], width=1.0)
    for e, p in (("ab", "left"), ("de", "right"), ("ad", "above right"), ("be", "below right"), ("cf", "above right")):
        u, v = TOP[e[0]], TOP[e[1]]
        c.label(((u[0] + v[0]) / 2, (u[1] + v[1]) / 2), r"\frac13", pos=p, size="footnotesize")
    c.segment((3.2, -1.45), (3.2, 1.45), color="accent", width=1.1, dash="dashed")
    for part, thick in ((LEFT, M), (RIGHT, N)):
        for e in part:
            on = e in thick
            c.segment(LOW[e[0]], LOW[e[1]], color="accent" if on else "ink", width=2.6 if on else 0.7)
    for v, p in TOP.items():
        c.point(p, v, pos=POS[v], r=2.0)
    for v, p in LOW.items():
        if v in "zy":
            h = 0.12
            c.polygon([(p[0] - h, p[1] - h), (p[0] + h, p[1] - h), (p[0] + h, p[1] + h), (p[0] - h, p[1] + h)], fill="ink", width=0.4)
            c.label((p[0], p[1] - 0.1), v, pos="below")
        else:
            c.point(p, v, pos=POS[v], r=2.0)
