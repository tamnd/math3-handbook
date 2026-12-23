"""G17, Chapter 1, fig:wmet-index.

(a) The ball of radius 4 of the free group on a and b. Full dots are the words with an even number of letters a or
a^-1. (b) The quotient of the Cayley graph by this subgroup H, with the vertices H and Ha and four edges.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R = 4
STEPS = {"a": (1, 0), "b": (0, 1), "A": (-1, 0), "B": (0, -1)}


def ball(n):
    out, sphere = [""], [""]
    for _ in range(n):
        sphere = [w + s for w in sphere for s in STEPS if not w or w[-1].swapcase() != s]
        out += sphere
    return out


def place(w):
    x = y = 0.0
    for k, s in enumerate(w):
        x, y = x + STEPS[s][0] * 2.0 ** -k, y + STEPS[s][1] * 2.0 ** -k
    return x, y


def even(w):
    return sum(s in "aA" for s in w) % 2 == 0


BALL = ball(R)
assert len(BALL) == 2 * 3 ** R - 1 == 161
# Each edge of the quotient joins the coset of the word with 0 or 1 letters a to the next one.
EDGES = [(v, (v + (s == "a")) % 2, s) for v in (0, 1) for s in "ab"]
assert len(EDGES) == 4 and [e[0] == e[1] for e in EDGES].count(True) == 2
assert len(EDGES) - (2 - 1) == 3          # the edges outside a maximal tree

ALT = ("Left: a tree that branches from a centre into crosses that get smaller. The dots change between full and open "
       "along each horizontal line and stay the same along each vertical line. Right: two vertices, H full and Ha "
       "open. A heavy arrow marked a goes from H to Ha, a thin arrow marked a goes back, and each vertex has a loop "
       "marked b.")


def bow(p, q, rise, n=41):
    t = np.linspace(0, 1, n)
    return [(p[0] + s * (q[0] - p[0]), rise * math.sin(math.pi * s)) for s in t]


def ring(x, side, r=0.32, n=61):
    """A circle through (x, 0) that lies on its left side (side = -1) or on its right side (side = 1)."""
    return [(x + side * r * (1 - math.cos(s)), r * math.sin(s)) for s in np.linspace(0, 2 * math.pi, n)]


def with_tip(c, pts, at=0.56, **kw):
    c.path(pts, **kw)
    c.path(pts[: int(at * len(pts))], arrow="->", **kw)


@figure("g17-wmet-index", size=(FULL, 2.8), panels=2, ratios=[1.35, 1], alt=ALT)
def index_two(a, b):
    for w in BALL[1:]:
        a.path([place(w[:-1]), place(w)], color="muted", width=0.5)
    for w in BALL:
        a.point(place(w), r=3.2 if not w else 1.9, color="ink", hollow=not even(w))
    a.label((0, 0), "1", pos=45, size="footnotesize", gap=3.5)
    a.label((1, 0), "a", pos=45, size="footnotesize", gap=2.5)
    a.label((0, 1), "b", pos=45, size="footnotesize", gap=2.5)
    p, q = (0, 0), (1.4, 0)
    with_tip(b, bow(p, q, 0.4), color="accent", width=1.8)
    with_tip(b, bow(q, p, -0.4), color="muted", width=0.8)
    for x, side in ((0, -1), (1.4, 1)):
        with_tip(b, ring(x, side), color="muted", width=0.8)
    b.point(p, r=3.2)
    b.point(q, r=3.2, hollow=True)
    b.label(p, "H", pos="below", gap=5.0)
    b.label(q, "Ha", pos="below", gap=5.0)
    b.label((0.7, 0.4), "a", pos="above", size="footnotesize", gap=3.5)
    b.label((0.7, -0.4), "a", pos="below", size="footnotesize", gap=3.5)
    b.label((-0.64, 0), "b", pos="left", size="footnotesize", gap=3.5)
    b.label((2.04, 0), "b", pos="right", size="footnotesize", gap=3.5)
    a.caption = "the ball of radius $4$"
    b.caption = "the quotient by $H$"
