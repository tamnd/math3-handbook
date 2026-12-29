"""G26, Chapter 3, fig:pltp-elimination. A region in the (x, t)-plane and its projection onto the x-axis.

The rows are t >= 0 and t >= x - 1 (lower bounds for t) and t <= 3 - x and t <= 1 + x/2 (upper bounds). The program
finds the corners of the region, checks that they are (-2, 0), (1, 0), (2, 1) and (4/3, 5/3), forms the four rows of
Fourier-Motzkin elimination, and checks that they are x <= 3, x <= 2, x >= -2 and x <= 4, so the projection is [-2, 2].
"""

from fractions import Fraction as Fr
from itertools import combinations

from mhb.figlib import FULL, figure

# rows (a, c, b) mean a x + c t <= b
ROWS = [(0, -1, 0), (1, -1, 1), (1, 1, 3), (-1, 2, 2)]


def corners(rows):
    out = []
    for (a1, c1, b1), (a2, c2, b2) in combinations(rows, 2):
        det = a1 * c2 - a2 * c1
        if det == 0:
            continue
        x = Fr(b1 * c2 - b2 * c1, det)
        t = Fr(a1 * b2 - a2 * b1, det)
        if all(a * x + c * t <= b for a, c, b in rows) and (x, t) not in out:
            out.append((x, t))
    return out


C = corners(ROWS)
assert set(C) == {(Fr(-2), Fr(0)), (Fr(1), Fr(0)), (Fr(2), Fr(1)), (Fr(4, 3), Fr(5, 3))}
UP = [r for r in ROWS if r[1] > 0]
LO = [r for r in ROWS if r[1] < 0]
NEW = []
for a1, c1, b1 in UP:
    for a2, c2, b2 in LO:
        a, b = -c2 * a1 + c1 * a2, -c2 * b1 + c1 * b2
        NEW.append(Fr(b, a) if a > 0 else -Fr(b, -a))  # a > 0: x <= b/a; a < 0: x >= b/a
SIGNS = [(-c2 * a1 + c1 * a2) > 0 for a1, c1, b1 in UP for a2, c2, b2 in LO]
assert sorted(zip(SIGNS, NEW)) == sorted([(True, Fr(3)), (True, Fr(2)), (False, Fr(-2)), (True, Fr(4))])
LOW = max(v for s, v in zip(SIGNS, NEW) if not s)
HIGH = min(v for s, v in zip(SIGNS, NEW) if s)
assert (LOW, HIGH) == (-2, 2)
assert min(p[0] for p in C) == LOW and max(p[0] for p in C) == HIGH

POLY = [(-2, 0), (1, 0), (2, 1), (4 / 3, 5 / 3)]
YB = -0.7

ALT = ("A shaded quadrilateral in the plane with corners (-2, 0), (1, 0), (2, 1) and (4/3, 5/3), bounded by four "
       "lines. Below it a thick segment from -2 to 2 shows its projection onto the x-axis, and dotted lines join "
       "the left and right corners to the ends of the segment.")


@figure("g26-pltp-elimination", size=(FULL * 0.7, 2.6), alt=ALT)
def elimination(ax):
    ax.segment((-2.8, 0), (3.4, 0), color="muted", width=0.5)
    ax.segment((0.6, -0.4), (3.2, 2.2), color="muted", width=0.5)
    ax.segment((0.8, 2.2), (3.4, -0.4), color="muted", width=0.5)
    ax.segment((-2.8, -0.4), (1.6, 1.8), color="muted", width=0.5)
    ax.region(POLY, color="accent", edge="accent")
    for p in POLY:
        ax.point(p, r=1.0)
    ax.segment((-2, YB), (2, YB), color="ink", width=1.4)
    ax.segment((-2, 0), (-2, YB), color="muted", width=0.5, dash="dotted")
    ax.segment((2, 1), (2, YB), color="muted", width=0.5, dash="dotted")
    ax.point((-2, YB), r=1.0)
    ax.point((2, YB), r=1.0)
    ax.label((-2, YB), "-2", pos="below")
    ax.label((2, YB), "2", pos="below")
    ax.label((0.4, 0.55), "P", pos="center")
    ax.label((3.2, 2.2), "t = x - 1", pos="right")
    ax.label((0.8, 2.2), "t = 3 - x", pos="above")
    ax.label((-2.8, -0.4), "t = 1 + x/2", pos="left")
    ax.label((3.4, 0), "t = 0", pos="right")
