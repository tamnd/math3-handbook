"""A20, Chapter 1, fig:gcmx-opening. The cone of the vectors v with Pv >= 0 for the four matrices of size two of the
opening section. The program computes the edges of each cone exactly: for det P != 0 the cone is P^(-1) applied to the
positive quadrant, so its edges are the columns of P^(-1), and for det P = 0 it is the line of the kernel. Checked: the
first cone lies in the positive quadrant, the second and third are the lines of (1, 1) and (2, 1), and the fourth lies
in the negative quadrant."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from fractions import Fraction  # noqa: E402
from math import hypot  # noqa: E402

MATRICES = [((2, -1), (-1, 2)), ((2, -2), (-2, 2)), ((2, -4), (-1, 2)), ((2, -3), (-3, 2))]
NAMES = ["P_1", "P_2", "P_3", "P_4"]


def edges(p):
    """The two edges of the cone {v : Pv >= 0}, or the kernel vector when det P = 0."""
    (a, b), (c, d) = p
    det = a * d - b * c
    if det == 0:
        return det, [(-b, a) if a > 0 and -b >= 0 else (b, -a)]
    inv = [[Fraction(d, det), Fraction(-b, det)], [Fraction(-c, det), Fraction(a, det)]]
    return det, [(inv[0][0], inv[1][0]), (inv[0][1], inv[1][1])]


DATA = [edges(p) for p in MATRICES]
assert [d for d, _ in DATA] == [3, 0, 0, -5]
assert all(x > 0 and y > 0 for x, y in DATA[0][1])
assert DATA[1][1] == [(2, 2)] and DATA[2][1] == [(4, 2)]
assert all(x < 0 and y < 0 for x, y in DATA[3][1])
for p, (_, es) in zip(MATRICES, DATA):                  # each edge vector v has Pv >= 0
    for x, y in es:
        assert p[0][0] * x + p[0][1] * y >= 0 and p[1][0] * x + p[1][1] * y >= 0

ALT = ("Four small coordinate planes side by side. In the first, a shaded wedge between the lines y = 2x and y = x/2 "
       "lies in the positive quadrant. In the second and third, the shaded set is a line through the origin, the line "
       "of (1, 1) and the line of (2, 1), with a dot at that vector. In the fourth, a shaded wedge lies in the "
       "negative quadrant, between the lines y = 3x/2 and y = 2x/3.")

L = 1.25


def unit(v):
    x, y = float(v[0]), float(v[1])
    n = hypot(x, y)
    return (L * x / n, L * y / n)


@figure("a20-gcmx-opening", size=(FULL, 1.75), panels=4, aspect="auto", alt=ALT)
def draw(*cs):
    for c, name, (det, es) in zip(cs, NAMES, DATA):
        c.view(-1.45, 1.45, -1.45, 1.45)
        c.segment((-1.4, 0), (1.4, 0), color="muted", width=0.5)
        c.segment((0, -1.4), (0, 1.4), color="muted", width=0.5)
        if det == 0:
            p = unit(es[0])
            c.segment((-p[0], -p[1]), p, color="accent", width=1.6)
            v = (0.7 * p[0], 0.7 * p[1])
            c.point(v, r=2.2, color="ink")
            c.label(v, r"\delta", pos="below right", size="footnotesize")
        else:
            p, q = unit(es[0]), unit(es[1])
            c.region([(0, 0), p, q], color="accent", k=0.35)
            c.segment((0, 0), p, color="accent", width=1.2)
            c.segment((0, 0), q, color="accent", width=1.2)
        c.label((0, 1.45), name, pos="above", size="footnotesize")
