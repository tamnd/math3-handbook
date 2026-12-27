"""A15, Chapter 2, fig:pgrp-commutator-form. The nonzero vectors of a symplectic space of 16 vectors, with two quadratic forms.

A vector is an even subset of {0, ..., 5} up to the complement, so a nonzero vector is a pair of numbers. The form b(X, Y) is the
parity of the common elements. The 15 lines are the triples of disjoint pairs. The quadratic forms with zeros 9 and 5 belong to a
partition into two triples and to one number."""

import math
from itertools import combinations

from mhb.figlib import FULL, figure

PTS = [frozenset(p) for p in combinations(range(6), 2)]
LINES = [t for t in combinations(PTS, 3) if len(t[0] | t[1] | t[2]) == 6]
assert len(PTS) == 15 == len(LINES)


def add(x, y):
    z = x ^ y
    return z if len(z) <= 2 else frozenset(range(6)) - z


HALF = {0, 1, 4}
Q9 = {x: 0 if len(x & HALF) == 1 else 1 for x in PTS} | {frozenset(): 0}
Q5 = {x: 0 if 5 in x else 1 for x in PTS} | {frozenset(): 0}
for q, zeros, full in ((Q9, 9, 6), (Q5, 5, 0)):
    assert sum(q[x] == 0 for x in PTS) == zeros and sum(all(q[x] == 0 for x in ln) for ln in LINES) == full
    assert all(q[add(x, y)] == (q[x] + q[y] + len(x & y)) % 2 for x in PTS for y in PTS if x != y)
ZERO5 = [x for x in PTS if Q5[x] == 0]
assert not any(sum(x in ln for x in ZERO5) > 1 for ln in LINES)


def pol(k, r):     # the direction of the corner number k of the pentagon
    t = math.radians(90 + 72 * k)
    return (r * math.cos(t), r * math.sin(t))


RIM = math.cos(math.radians(36))
POS = {}
for i in range(5):
    POS[frozenset([(i + 2) % 5, (i - 2) % 5])] = pol(3 * i, 1)
    POS[frozenset([i, 5])] = pol(3 * i + 2.5, RIM)
    POS[frozenset([(i + 1) % 5, (i - 1) % 5])] = pol(3 * i, 0.4)
assert len(POS) == 15


def way(ln):
    """The straight line or the arc through the three points of a line."""
    a, b = max(combinations(ln, 2), key=lambda t: math.dist(POS[t[0]], POS[t[1]]))
    m = next(x for x in ln if x not in (a, b))
    p, q, w = POS[a], POS[b], POS[m]
    if abs((q[0] - p[0]) * (w[1] - p[1]) - (q[1] - p[1]) * (w[0] - p[0])) < 1e-9:
        return [p, q]
    mid = next(x for x in ln if 5 in x)
    p, q = (POS[x] for x in ln if x != mid)
    w = POS[mid]
    d = 2 * (p[0] * (q[1] - w[1]) + q[0] * (w[1] - p[1]) + w[0] * (p[1] - q[1]))
    s, t, u = (x * x + y * y for x, y in (p, q, w))
    o = ((s * (q[1] - w[1]) + t * (w[1] - p[1]) + u * (p[1] - q[1])) / d,
         (s * (w[0] - q[0]) + t * (p[0] - w[0]) + u * (q[0] - p[0])) / d)
    r = math.dist(o, p)
    a0, a1, aw = (math.atan2(y - o[1], x - o[0]) for x, y in (p, q, w))
    span = (a1 - a0) % (2 * math.pi)
    if (aw - a0) % (2 * math.pi) > span:
        a0, span = a1, 2 * math.pi - span
    return [(o[0] + r * math.cos(a0 + span * k / 40), o[1] + r * math.sin(a0 + span * k / 40)) for k in range(41)]


ALT = ("Twice the same picture of 15 points and 15 lines: the corners of a pentagon, the middles of its sides, five points inside, the "
       "five sides, the five lines from a corner to the middle of the opposite side, and five arcs through a middle of a side and two inside "
       "points. Left: nine points are filled and six lines are thick, and each thick line has three filled points. Right: only the five "
       "middles of the sides are filled. No line has two of them.")


def doily(c, q):
    for ln in LINES:
        full = all(q[x] == 0 for x in ln)
        c.path(way(ln), color="accent" if full else "muted", width=1.8 if full else 0.6)
    for x, p in POS.items():
        c.circle(p, 0.05, color="ink", width=0.8, fill="ink" if q[x] == 0 else "white")


@figure("a15-pgrp-commutator-form", size=(FULL, 2.6), panels=2, alt=ALT)
def commutator_form(a, b):
    doily(a, Q9)
    a.caption = r"$D_4 \circ D_4$"
    doily(b, Q5)
    b.caption = r"$D_4 \circ Q_8$"
