"""P7, Chapter 2, fig:dcsn-risk-set. The risk set of a test between two coins after three tosses.

A rule names the second coin with the chance phi(x) after x heads. The risk vector is linear in phi, so the risk set is
the convex hull of the points of the 16 rules without random draws. The program computes the hull, the value on the
diagonal and the separating line, and checks 7/27 and 23/68.
"""

from fractions import Fraction as F
from math import comb

from mhb.figlib import FULL, figure


def binom(p):
    return [comb(3, x) * p**x * (1 - p) ** (3 - x) for x in range(4)]


def corners(a, b):
    """The corners on the lower left side: name the second coin after at least m heads."""
    return [(sum(binom(a)[m:], F(0)), sum(binom(b)[:m], F(0))) for m in range(5)]


def value(low):
    """The point of the lower left side on the diagonal, and the weights of the line there."""
    for (x0, y0), (x1, y1) in zip(low, low[1:]):
        if x0 >= y0 and x1 <= y1:
            t = (x0 - y0) / ((x0 - y0) + (y1 - x1))
            return x0 + t * (x1 - x0), (y1 - y0, x0 - x1)


SETS = []
for a, b, v in ((F(1, 3), F(2, 3), F(7, 27)), (F(1, 2), F(3, 4), F(23, 68))):
    low = corners(a, b)
    val, (w1, w2) = value(low)
    assert val == v
    if v == F(7, 27):
        w1, w2 = 1, 1
    else:
        assert F(w1, w1 + w2) == F(9, 17)
    pa, pb = binom(a), binom(b)
    for j in range(16):
        r1 = sum(pa[x] for x in range(4) if j >> x & 1)
        r2 = sum(pb[x] for x in range(4) if not j >> x & 1)
        assert w1 * r1 + w2 * r2 >= (w1 + w2) * val
    SETS.append((low, val, w1, w2))

ALT = ("Two unit squares with a shaded convex set with eight corners that joins the points (1, 0) and (0, 1). A small "
       "square with a corner at 0 touches the shaded set from below, and a straight line passes between the two. (a) "
       "They touch at a corner of the set, at 0.26 on the diagonal. (b) They touch inside an edge, at 0.34.")


@figure("p7-dcsn-risk-set", size=(FULL, 2.55), panels=2, alt=ALT)
def risk_set(a, b):
    for c, (low, val, w1, w2) in zip((a, b), SETS):
        c.axes(0, 1, 0, 1, xlabel="s_1", ylabel="s_2", xticks=[1], yticks=[1], over=0.12)
        lower = [(float(x), float(y)) for x, y in low]
        upper = [(1 - x, 1 - y) for x, y in lower]
        c.region(lower[:-1] + upper[:-1], edge="accent", width=1.2)
        v = float(val)
        c.region([(0, 0), (v, 0), (v, v), (0, v)], color="ink", k=0.75, edge="ink", width=0.6)
        t = v * float(w1 + w2)
        ends = [(t / float(w1), 0.0), (0.0, t / float(w2))]
        c.segment(*ends, color="ink", width=1.0, dash="dashed")
        for q in lower:
            c.point(q, color="accent", r=1.5)
        c.point((v, v), color="ink", r=1.9)
        c.label((0.55, 0.55), "S", pos="center", color="accent")
        c.label((v / 2, v / 2), "Q", pos="center")
    a.caption = "chances 1/3 and 2/3"
    b.caption = "chances 1/2 and 3/4"
