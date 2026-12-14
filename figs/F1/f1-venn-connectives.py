"""F1, Chapter 1, fig:stmt-venn-connectives. The truth sets of not p, p and q, p or q, and p implies q.

The rectangle holds all situations; the discs P and Q are the situations where p and where q are true. The program
computes the lens P and Q and the crescent P minus Q from the two meeting points of the circles, and checks each
region against the truth table of its formula at sample points.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint
from mhb.figlib.tikz import FILL

RECT = [(0, 0), (4, 0), (4, 2.6), (0, 2.6)]
CP, CQ, R = np.array([1.55, 1.3]), np.array([2.45, 1.3]), 0.95
H = math.sqrt(R ** 2 - ((CQ[0] - CP[0]) / 2) ** 2)
A = math.degrees(math.atan2(H, (CQ[0] - CP[0]) / 2))       # angle of the meeting points seen from the centre of P


def arc(c0, a0, a1, n=40):
    t = np.radians(np.linspace(a0, a1, n))
    return [tuple(c0 + R * np.array([math.cos(u), math.sin(u)])) for u in t]


DISC_P = arc(CP, 0, 360, 90)
DISC_Q = arc(CQ, 0, 360, 90)
LENS = arc(CP, -A, A) + arc(CQ, 180 - A, 180 + A)               # P and Q
CRESCENT = arc(CP, A, 360 - A) + arc(CQ, 180 + A, 180 - A)      # P without Q


def inside(pt, poly):
    """Even-odd test of a point in a polygon."""
    x, y = pt
    k = False
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
            k = not k
    return k


for pt in [(0.8, 1.3), (2.0, 1.3), (3.2, 1.3), (0.2, 0.2), (2.0, 2.4)]:
    p, q = np.linalg.norm(np.array(pt) - CP) < R, np.linalg.norm(np.array(pt) - CQ) < R
    assert inside(pt, LENS) == (p and q)
    assert inside(pt, CRESCENT) == (p and not q)

ALT = ("Four panels, each a rectangle with two overlapping discs P and Q. (a) Everything outside P is shaded. "
       "(b) Only the overlap of P and Q is shaded. (c) Both discs are shaded. (d) Everything is shaded except the "
       "part of P outside Q.")


def frame(c, caption):
    c.polygon(RECT, color="ink", width=0.6)
    c.circle(CP, R, color="ink", width=0.7)
    c.circle(CQ, R, color="ink", width=0.7)
    c.label(CP + np.array([-0.55, 0.55]), "P", pos="center")
    c.label(CQ + np.array([0.55, 0.55]), "Q", pos="center")
    c.caption = caption


@figure("f1-venn-connectives", size=(FULL, 1.25), panels=4, alt=ALT)
def venn(a, b, c, d):
    fill = tint("accent", 0.7)
    a.polygon(RECT, color=None, fill=fill, layer=FILL)
    a.polygon(DISC_P, color=None, fill="white", layer=FILL)
    frame(a, r"$\neg p$")
    b.polygon(LENS, color=None, fill=fill, layer=FILL)
    frame(b, r"$p \wedge q$")
    c.polygon(DISC_P, color=None, fill=fill, layer=FILL)
    c.polygon(DISC_Q, color=None, fill=fill, layer=FILL)
    frame(c, r"$p \vee q$")
    d.polygon(RECT, color=None, fill=fill, layer=FILL)
    d.polygon(CRESCENT, color=None, fill="white", layer=FILL)
    frame(d, r"$p \Rightarrow q$")
