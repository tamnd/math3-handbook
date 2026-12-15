"""T1, Chapter 7, fig:cfr-lattice-sail. The lattice points near the line p = sqrt(2) q and Klein's sails.

The convergents p/q of sqrt(2) are the corners of the two sails: the boundaries of the convex hulls of the lattice
points (q, p) other than the origin on either side of the line, in the quarter plane q, p >= 0. The corners are
(1, 0), (1, 1), (5, 7), (29, 41) below and (0, 1), (2, 3), (12, 17) above. The program checks that no lattice point
lies between a sail and the line.
"""

import math

from mhb.figlib import WIDE, figure

R = math.sqrt(2)
QM, PM = 7, 10
LOW = [(1, 0), (1, 1), (5, 7), (29, 41)]
HIGH = [(0, 1), (2, 3), (12, 17), (70, 99)]


def side(a, b, p):
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


# Each edge of the lower sail has all lattice points below the line on its right (or on it), and each edge of the
# upper sail has all lattice points above the line on its left (or on it).
for q in range(0, 71):
    for p in range(0, 100):
        if (q, p) == (0, 0):
            continue
        if p < R * q:
            assert all(side(a, b, (q, p)) <= 0 for a, b in zip(LOW, LOW[1:]))
        else:
            assert all(side(a, b, (q, p)) >= 0 for a, b in zip(HIGH, HIGH[1:]))
assert all(abs(p * p - 2 * q * q) == 1 for q, p in LOW[1:] + HIGH[1:])

ALT = ("A square grid of lattice points (q, p) with q from 0 to 7 and p from 0 to 10, and the line p = sqrt 2 q "
       "through the origin. A blue broken line through the lattice points (1, 0), (1, 1) and (5, 7) bounds the "
       "points below the line; a teal broken line through (0, 1) and (2, 3), heading for (12, 17), bounds the points above it. "
       "The corners are the convergents of sqrt 2.")


@figure("t1-cfr-lattice-sail", size=(WIDE, 3.0), alt=ALT)
def sail(c):
    c.view(-0.6, QM + 0.5, -0.6, PM + 0.5)
    for q in range(0, QM + 1):
        for p in range(0, PM + 1):
            c.point((q, p), color="muted", r=0.6)
    c.axes(0, QM, 0, PM, xlabel="q", ylabel="p", xticks=[5], yticks=[5], over=0.3)
    c.segment((0, 0), (PM / R, PM), color="series2", width=0.8)
    c.label((PM / R, PM), r"p = \sqrt 2\, q", pos="right", size="scriptsize", color="series2")
    c.path(LOW, color="series1", width=0.9)
    c.path(HIGH, color="series3", width=0.9)
    for q, p in LOW[1:3]:
        c.point((q, p), color="series1", r=1.7, label=rf"\tfrac{{{p}}}{{{q}}}", pos="below right", size="scriptsize")
    for q, p in HIGH[1:2]:
        c.point((q, p), color="series3", r=1.7, label=rf"\tfrac{{{p}}}{{{q}}}", pos="above left", size="scriptsize")
