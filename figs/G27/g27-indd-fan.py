"""G27, Chapter 5, fig:indd-fan. The Cantor fan.

The vertex is v = (1/2, 1). The program draws the segments from v to the 32 ends of the 16 intervals of level 4
of the Cantor set, and these intervals on the bottom line. The picture scales x by 4.4 and y by 2.2. A point p
lies at the height t = 0.45 on the segment to the end c = 2/9. A dashed circle of radius 0.32 (in the scaled
units) around p stands for the boundary of a small open set; the program finds the points where it crosses the
segments and checks that it crosses at least four of them, and that p lies on its segment. The label p stands
above p and to its left, away from its segment, which rises to the right, and from the segments to the ends up to 1/9.
"""

import math
from fractions import Fraction
from itertools import product

from mhb.figlib import FULL, figure

SX, SY = 4.4, 2.2
V = (0.5 * SX, 1.0 * SY)


def interval(w):
    left = sum(Fraction(2 * int(d), 3 ** (k + 1)) for k, d in enumerate(w))
    return left, left + Fraction(1, 3 ** len(w))


LEVEL = [interval("".join(p)) for p in product("01", repeat=4)]
ENDS = sorted({float(e) for iv in LEVEL for e in iv})
assert len(ENDS) == 32


def phi(c, t):
    return (((1 - t) * c + t / 2) * SX, t * SY)


C0, T0, RAD = 2 / 9, 0.45, 0.32
P = phi(C0, T0)
assert any(abs(e - C0) < 1e-12 for e in ENDS)


def crossings(c):
    """The points where the segment from (c, 0) to v meets the circle around P."""
    a = (c * SX, 0.0)
    dx, dy = V[0] - a[0], V[1] - a[1]
    fx, fy = a[0] - P[0], a[1] - P[1]
    qa, qb, qc = dx * dx + dy * dy, 2 * (fx * dx + fy * dy), fx * fx + fy * fy - RAD * RAD
    disc = qb * qb - 4 * qa * qc
    if disc < 0:
        return []
    out = []
    for s in ((-qb - math.sqrt(disc)) / (2 * qa), (-qb + math.sqrt(disc)) / (2 * qa)):
        if 0 <= s <= 1:
            out.append((a[0] + s * dx, a[1] + s * dy))
    return out


HITS = [q for c in ENDS for q in crossings(c)]
assert sum(1 for c in ENDS if crossings(c)) >= 4

ALT = ("Many straight segments fan out from a vertex v at the top to the points of a Cantor set on a bottom "
       "line, drawn as 16 short intervals. A point p on one segment is surrounded by a dashed circle, and dots "
       "mark where the circle crosses the nearby segments.")


@figure("g27-indd-fan", size=(FULL * 0.85, 2.5), panels=1, alt=ALT)
def plot(c):
    for e in ENDS:
        c.segment((e * SX, 0.0), V, color="muted", width=0.45)
    for a, b in LEVEL:
        c.segment((float(a) * SX, 0.0), (float(b) * SX, 0.0), color="ink", width=1.8)
    c.circle(P, RAD, color="accent", width=1.0, dash="dashed")
    for q in HITS:
        c.point(q, color="accent", r=1.3)
    c.point(P, "p", pos="above left", color="ink", r=1.7)
    c.point(V, "v", pos="above", color="ink")
    c.label((SX, 0.0), "C", pos="right", size="footnotesize")
    c.view(-0.15, SX + 0.35, -0.2, SY + 0.3)
