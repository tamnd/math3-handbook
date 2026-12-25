"""N6, Chapter 1, fig:riem-opening. One area, sliced in two ways.

The function f(x) = 0.5 + 0.25 sin(2 pi x) + 0.17 sin(6 pi x + 1/2) on [0, 1].
(a) Riemann: ten equal pieces of the domain, each with a bar as high as f at the left end of the piece.
(b) Lebesgue: the levels 0 = y_0 < 0.2 < 0.4 < 0.6 < 0.8 cut the area under the graph into horizontal slabs. In the
slab from y_(k-1) to y_k the program shades the rectangles over the set {f >= y_k}, where the whole slab lies under
the graph. It marks on the axis the set {0.6 <= f < 0.8}, a union of three intervals.

The program finds the level sets as unions of intervals from 20000 sample points and checks the number of pieces.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return 0.5 + 0.25 * math.sin(2 * math.pi * x) + 0.17 * math.sin(6 * math.pi * x + 0.5)


N = 20000
XS = [(j + 0.5) / N for j in range(N)]
LEV = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
assert 0.0 < min(map(f, XS)) and max(map(f, XS)) < 1.0


def where(test):
    """The set of x in [0, 1] where test(f(x)) holds, as a list of intervals."""
    out, start = [], None
    for j, x in enumerate(XS):
        inside = test(f(x))
        if inside and start is None:
            start = j / N
        if not inside and start is not None:
            out.append((start, j / N))
            start = None
    if start is not None:
        out.append((start, 1.0))
    return out


ABOVE = [where(lambda v, y=y: v >= y) for y in LEV[1:-1]]
BAND = where(lambda v: 0.6 <= v < 0.8)
assert [len(s) for s in ABOVE] == [2, 3, 2, 1] and len(BAND) == 3
ALT = ("Two panels with the same wavy graph above [0, 1]. Left: ten bars of equal width, each as high as the graph "
       "at its left end. Right: dashed horizontal lines at the heights 0.2, 0.4, 0.6 and 0.8; the area under the "
       "graph is cut into horizontal slabs, and three short intervals on the axis are marked, where the graph lies "
       "between 0.6 and 0.8.")


@figure("n6-riem-opening", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    for p in (a, b):
        p.axes(0, 1.08, 0, 1.0, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1],
               xticklabels=[r"\tfrac12", "1"], yticklabels=[r"\tfrac12", "1"])
    for k in range(10):
        lo, hi = k / 10, (k + 1) / 10
        v = f(lo)
        a.region([(lo, 0), (hi, 0), (hi, v), (lo, v)], color="accent", edge="accent", width=0.4)
    a.function(f, 0, 1, n=300, color="ink", width=1.0)
    a.caption = "cut the domain"
    for y in LEV[1:-1]:
        b.segment((0, y), (1.0, y), color="muted", width=0.4, dash="dashed")
    for k, pieces in enumerate(ABOVE):
        y0, y1 = LEV[k], LEV[k + 1]
        for lo, hi in pieces:
            b.region([(lo, y0), (hi, y0), (hi, y1), (lo, y1)], color="accent", edge="accent", width=0.4)
    for lo, hi in BAND:
        b.segment((lo, 0), (hi, 0), color="accent", width=2.6)
        b.helper((lo, 0), (lo, f(lo)))
        b.helper((hi, 0), (hi, f(hi)))
    b.function(f, 0, 1, n=300, color="ink", width=1.0)
    b.caption = "cut the range"
