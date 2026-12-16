"""G2, Chapter 1, fig:hax-pasch. Pasch's axiom.

A line l that passes through no corner of the triangle ABC enters it through the point D of the side AB, and leaves it
through the point E of the side AC. The program takes l through D and E and checks that it misses the segment BC and
passes through no corner.
"""

import numpy as np

from mhb.figlib import figure

A, B, C = np.array([0.0, 0.0]), np.array([3.0, 0.0]), np.array([1.1, 2.0])
D = A + 0.6 * (B - A)
E = A + 0.62 * (C - A)
U = E - D


def side(p):
    """The sign of p against the line l through D and E."""
    w = p - D
    return np.sign(U[0] * w[1] - U[1] * w[0])


assert side(A) * side(B) < 0 and side(A) * side(C) < 0      # l crosses AB and AC
assert side(B) * side(C) > 0                                # and misses BC
assert all(side(p) != 0 for p in (A, B, C))                 # it passes through no corner
P, Q = D - 0.55 * U, D + 1.75 * U

ALT = ("A triangle ABC with A at the lower left, B at the lower right and C at the top. A line l crosses the base AB "
       "at a point D and the side AC at a point E, and runs on past E without meeting the side BC.")


@figure("g2-hax-pasch", size=(3.0, 2.0), alt=ALT)
def pasch(c):
    c.polygon([A, B, C], width=1.0)
    c.segment(P, Q, color="accent", width=1.1)
    c.label(Q, r"\ell", pos="above left", color="accent")
    c.point(A, "A", pos="below left")
    c.point(B, "B", pos="below right")
    c.point(C, "C", pos="above")
    c.point(D, "D", pos="below left", color="accent")
    c.point(E, "E", pos="left", color="accent")
