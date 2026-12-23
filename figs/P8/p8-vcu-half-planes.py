"""P8, Chapter 9, fig:vcu-half-planes. The eight subsets of three points, each with a half-plane that cuts it out.

The program finds for each subset a line that separates it from the other points, half way between the two parts, and
checks the side of each point. The part of a square on the side of the subset is grey.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure

PTS = np.array([[-0.62, -0.42], [0.62, -0.42], [0.0, 0.62]])
BOX = 1.15


def separate(inside):
    """A unit vector u and a number h with <u, x> > h exactly for the points inside, with the widest gap."""
    if not inside:
        return np.array([0.0, 1.0]), 0.88
    if len(inside) == 3:
        return np.array([0.0, 1.0]), -0.78
    best = (-1.0, None, None)
    for k in range(720):
        t = 2 * math.pi * k / 720
        u = np.array([math.cos(t), math.sin(t)])
        v = PTS @ u
        low, high = max(v[i] for i in range(3) if i not in inside), min(v[i] for i in inside)
        if high - low > best[0]:
            best = (high - low, u, (high + low) / 2)
    assert best[0] > 0.5
    return best[1], best[2]


def clip(u, h):
    """The part of the square [-BOX, BOX]^2 with <u, x> >= h."""
    sq = [np.array(p) for p in ((-BOX, -BOX), (BOX, -BOX), (BOX, BOX), (-BOX, BOX))]
    out = []
    for p, q in zip(sq, sq[1:] + sq[:1]):
        a, b = u @ p - h, u @ q - h
        if a >= 0:
            out.append(p)
        if a * b < 0:
            out.append(p + a / (a - b) * (q - p))
    return [tuple(map(float, p)) for p in out]


SUBSETS = [s for k in range(4) for s in itertools.combinations(range(3), k)]
CUTS = [separate(s) for s in SUBSETS]
assert len(SUBSETS) == 8
for s, (u, h) in zip(SUBSETS, CUTS):
    assert {i for i in range(3) if PTS[i] @ u > h} == set(s)

ALT = ("Eight small squares with the same three points at the corners of a triangle. In each one a grey part on one "
       "side of a line holds the full dots: none, each single point, each pair, and all three.")


@figure("p8-vcu-half-planes", size=(0.95 * FULL, 1.55), panels=8, cols=8, alt=ALT)
def half_planes(*cs):
    for c, s, (u, h) in zip(cs, SUBSETS, CUTS):
        c.region(clip(u, h), color="ink", k=0.82)
        c.polygon([(-BOX, -BOX), (BOX, -BOX), (BOX, BOX), (-BOX, BOX)], color="muted", width=0.4)
        for i, p in enumerate(PTS):
            c.point(tuple(map(float, p)), color="accent" if i in s else "ink", r=2.0, hollow=i not in s)
