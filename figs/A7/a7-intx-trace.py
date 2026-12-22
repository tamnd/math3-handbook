"""A7, Chapter 5, fig:intx-trace. The trace form of Z[i] and its dual lattice (1/2) Z[i].

For x = a + bi and y = c + di, Tr(xy) = 2(ac - bd). The y with Tr(xy) in Z for all x in Z[i] form (1/2) Z[i], and
the dual basis of 1, i is 1/2, -i/2. Filled points are Z[i], hollow points the rest of the dual lattice. The shaded
unit square without its top and right sides holds 4 = |disc Z[i]| points of the dual lattice. The program checks all of this on a grid.
"""

from fractions import Fraction as F
from itertools import product

from mhb.figlib import WIDE, figure


def tr(x, y):
    (a, b), (c, d) = x, y
    return 2 * (a * c - b * d)


BASIS = [(1, 0), (0, 1)]
DUAL = [(F(1, 2), 0), (0, F(-1, 2))]
assert [[tr(w, v) for v in DUAL] for w in BASIS] == [[1, 0], [0, 1]]
GRID = [(F(a, 4), F(b, 4)) for a, b in product(range(-8, 9), repeat=2)]
DUAL_LATTICE = [y for y in GRID if all(tr(x, y).denominator == 1 for x in BASIS)]
assert all((2 * u).denominator == 1 and (2 * v).denominator == 1 for u, v in DUAL_LATTICE)
assert len([y for y in DUAL_LATTICE if 0 <= y[0] < 1 and 0 <= y[1] < 1]) == 4
DISC = tr(BASIS[0], BASIS[0]) * tr(BASIS[1], BASIS[1]) - tr(BASIS[0], BASIS[1]) ** 2
assert DISC == -4

ALT = ("Dots at the points of the dual lattice (1/2) Z[i] in the square from -1.5 to 1.5. Those in Z[i] are filled and "
       "the others hollow. A shaded unit square with corner 0; without its top and right sides it holds four dots. Accent arrows go from 0 to 1/2 and "
       "from 0 to -i/2.")

COL = "accent"
M = 1.5


@figure("a7-intx-trace", size=(WIDE * 0.75, 2.3), alt=ALT)
def trace(c):
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color=COL)
    c.segment((-M - 0.2, 0), (M + 0.2, 0), color="muted", width=0.4)
    c.segment((0, -M - 0.2), (0, M + 0.2), color="muted", width=0.4)
    for u, v in DUAL_LATTICE:
        if abs(u) <= M and abs(v) <= M:
            whole = u.denominator == 1 and v.denominator == 1
            c.point((float(u), float(v)), color=COL if whole else "ink", hollow=not whole, r=2.0 if whole else 1.5)
    c.arrow((0, 0), (0.5, 0), color=COL, width=0.9)
    c.arrow((0, 0), (0, -0.5), color=COL, width=0.9)
    c.label((0.5, 0), r"\tfrac12", pos="below", size="footnotesize", halo=True)
    c.label((0, -0.5), r"-\tfrac i2", pos="left", size="footnotesize", halo=True)
    c.label((1, 0), "1", pos="below right", size="footnotesize")
    c.label((0, 1), "i", pos="above left", size="footnotesize")
