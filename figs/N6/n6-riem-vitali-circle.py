"""N6, Chapter 1, fig:riem-vitali-circle. Three classes of the relation x ~ y when x - y is rational.

The circle is [0, 1) with its ends glued, the point x drawn at the angle 90 - 360 x degrees. Each class is
x + Q taken mod 1. The figure shows, for the three starting points 0, sqrt(2) - 1 and pi - 3, the twelve points
x + r with r = 0, 1/2, 1/3, 2/3, 1/4, 3/4, 1/5, 2/5, 3/5, 4/5, 1/6, 5/6. Each class is dense in the circle, and no
two classes meet. The arrow is the turn by 1/4, which takes each class to itself. The ring around one point of
each class is the choice that a Vitali set makes.

The program checks that the 24 points are distinct and that points of different classes are at least 0.016 apart.
"""

import math
from fractions import Fraction

from mhb.figlib import HALF, figure

RS = [Fraction(k, 8) for k in range(8)]
BASE = [(0.0, "0", "series1"), (math.sqrt(2) - 1, r"\sqrt2 - 1", "series2"), (math.pi - 3, r"\pi - 3", "series3")]
CLASSES = [[(x0 + float(r)) % 1.0 for r in RS] for x0, _, _ in BASE]
PICK = [CLASSES[0][2], CLASSES[1][5], CLASSES[2][7]]


def gap(s, t):
    d = abs(s - t) % 1.0
    return min(d, 1.0 - d)


assert len({round(x, 12) for c in CLASSES for x in c}) == 24
assert min(gap(s, t) for i in range(3) for j in range(i) for s in CLASSES[i] for t in CLASSES[j]) > 0.016


def at(x, r=1.0):
    a = math.radians(90 - 360 * x)
    return (r * math.cos(a), r * math.sin(a))


ALT = ("A circle with 24 dots in three colours, eight of each colour, spread around it with no two colours "
       "meeting. The starting points 0, square root of 2 minus 1, and pi minus 3 are labelled. A curved arrow "
       "outside the circle turns a quarter of the way round. One dot of each colour has a ring around it.")


@figure("n6-riem-vitali-circle", size=(HALF * 1.25, 2.6), aspect="equal", alt=ALT)
def vitali_circle(c):
    c.circle((0, 0), 1.0, color="muted", width=0.6)
    for (x0, name, col), pts in zip(BASE, CLASSES):
        for x in pts:
            c.point(at(x), color=col, r=1.9)
        c.label(at(x0, 1.0), name, pos=90 - 360 * x0, color=col, size="footnotesize", gap=4.5)
    for x, (_, _, col) in zip(PICK, BASE):
        c.circle(at(x), 0.075, color=col, width=0.6)
    arc = [at(t / 60 * 0.25, 1.32) for t in range(61)]
    c.path(arc, color="ink", width=0.7, arrow="->")
    c.label(at(0.125, 1.32), r"+\tfrac14", pos=45, size="footnotesize")
