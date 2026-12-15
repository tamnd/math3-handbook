"""P1, Chapter 1, fig:ps-vitali. Classes of [0, 1) for the relation "x - y is rational".

Each row is a piece of one class: the points x + r taken modulo 1, for the rationals r = p/q in [0, 1) with q <= 6.
The rows show the classes of 0, of sqrt(2) - 1 and of pi - 3. Each class is countable and dense; a Vitali set V
takes one point of each class, here the point in the accent. The last row shows these chosen points of V. The
program checks that the three classes do not meet on the drawn points.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

RATS = sorted({Fraction(p, q) for q in range(1, 7) for p in range(q)})
REPS = [(0.0, r"0 + \mathbb{Q}"), (math.sqrt(2) - 1, r"\sqrt2 + \mathbb{Q}"), (math.pi - 3, r"\pi + \mathbb{Q}")]
CLASSES = [[(x + float(r)) % 1 for r in RATS] for x, _ in REPS]
for i in range(3):
    for j in range(i + 1, 3):
        assert min(abs(a - b) for a in CLASSES[i] for b in CLASSES[j]) > 1e-3

ALT = ("Four rows over the interval from 0 to 1. The first three rows show dots of three classes: the rationals "
       "with small denominators, the same shifted by the square root of 2, and shifted by pi. In each row one dot "
       "is in the accent. The last row, V, holds only the three accent dots.")

S, DY = 4.4, 0.36


@figure("p1-vitali", size=(FULL, 1.9), alt=ALT)
def vitali(c):
    rows = len(REPS) + 1
    for k in range(rows):
        y = -k * DY
        c.segment((0, y), (S, y), color="muted", width=0.4)
        c.tick((0, y), (0, 1), length=3)
        c.tick((S, y), (0, 1), length=3)
    for k, ((x, lab), pts) in enumerate(zip(REPS, CLASSES)):
        y = -k * DY
        for p in pts:
            c.point((p * S, y), r=1.2, color="ink")
        c.point((x * S, y), r=2.0, color="accent")
        c.label((S, y), lab, pos="right", size="footnotesize", gap=6)
    y = -len(REPS) * DY
    for x, _ in REPS:
        c.point((x * S, y), r=2.0, color="accent")
    c.label((S, y), r"V", pos="right", color="accent", size="footnotesize", gap=6)
    c.label((0, 0), "0", pos="above", size="footnotesize", gap=4)
    c.label((S, 0), "1", pos="above", size="footnotesize", gap=4)
