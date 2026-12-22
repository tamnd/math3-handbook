"""G6, Chapter 2, fig:brc-quotient. The quotient of a torus by z -> -z.

The lattice has the periods w1 = 2 and w2 = 0.6 + 1.5i. A point s w1 + t w2 of the parallelogram goes to
(1 - s) w1 + (1 - t) w2 modulo the lattice, so the half s <= 1/2 is a fundamental region; it is shaded. The program
checks that the four points with 2z in the lattice are fixed modulo the lattice, that a sample of other points is
not, and that the map sends the half s < 1/2 onto the half s > 1/2. On the right the quotient sphere carries the four
images of the fixed points.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

W1, W2 = complex(2, 0), complex(0.6, 1.5)


def neg(s, t):
    """-(s w1 + t w2), as coordinates in [0, 1)."""
    return (-s) % 1, (-t) % 1


FIXED = [(Fr(0), Fr(0)), (Fr(1, 2), Fr(0)), (Fr(0), Fr(1, 2)), (Fr(1, 2), Fr(1, 2))]
assert all(neg(s, t) == (s, t) for s, t in FIXED)
assert all(neg(Fr(i, 7), Fr(j, 5)) != (Fr(i, 7), Fr(j, 5)) for i in range(7) for j in range(5) if (i, j) != (0, 0))
assert all(neg(Fr(i, 9), Fr(j, 9))[0] > Fr(1, 2) for i in range(1, 4) for j in range(1, 9))
PAIR = (0.25, 0.3)
X0 = 4.4


def p(s, t):
    z = s * W1 + t * W2
    return (z.real, z.imag)


ALT = ("On the left a parallelogram whose left half is shaded, with the four fixed points marked: the corner zero, the "
       "midpoints of the two lower sides and the centre. Two points symmetric about the centre are joined by a dashed "
       "line. An arrow goes to a sphere on the right with four marked points, the branch points of the quotient map.")


@figure("g6-brc-quotient", size=(FULL * 0.8, 1.7), alt=ALT)
def plot(ax):
    ax.region([p(0, 0), p(0.5, 0), p(0.5, 1), p(0, 1)], color="accent", k=0.8)
    ax.polygon([p(0, 0), p(1, 0), p(1, 1), p(0, 1)], color="muted", width=0.6)
    ax.segment(p(0.5, 0), p(0.5, 1), color="muted", width=0.5, dash="dashed")
    for s, t in FIXED:
        ax.point(p(float(s), float(t)), r=1.9)
    ax.label(p(0, 0), "0", pos="below left", size="footnotesize")
    s, t = PAIR
    ax.point(p(s, t), color="accent", r=1.9)
    ax.point(p(1 - s, 1 - t), color="accent", r=1.9)
    ax.label(p(s, t), "z", pos="below", size="footnotesize")
    ax.label(p(1 - s, 1 - t), "-z", pos="above", size="footnotesize")
    ax.arrow((2.95, 0.75), (3.45, 0.75), width=0.7)
    c = (X0, 0.75)
    ax.circle(c, 0.8, width=0.6)
    ax.path([(X0 + 0.8 * math.cos(u), 0.75 - 0.22 * math.sin(u)) for u in [math.pi * k / 40 for k in range(41)]],
            color="muted", width=0.5)
    ax.path([(X0 + 0.8 * math.cos(u), 0.75 + 0.22 * math.sin(u)) for u in [math.pi * k / 40 for k in range(41)]],
            color="muted", width=0.5, dash="dashed")
    for u in (0.12, 0.38, 0.62, 0.88):
        ax.point((X0 + 0.8 * math.cos(math.pi * u), 0.75 - 0.22 * math.sin(math.pi * u)), r=1.9)
