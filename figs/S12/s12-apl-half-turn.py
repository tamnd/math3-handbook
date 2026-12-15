"""S12, Chapter 1, fig:apl-half-turn. The proof of the test for parallel lines, as a drawing of a case that cannot
happen. The transversal crosses l at A and m at B with equal alternate angles, and M is the middle of AB. If l and m
met at a point P on the right, the half turn about M would take l onto m and m onto l, so it would give a second
common point P' on the left. Two different lines cannot meet twice.

Method: A = (-0.3, 1), B = (0.3, -1), M = (0, 0), P = (5, 0.35), and P' = -P is the image of P under the half turn
about M. The lines l and m are drawn through P; their images, drawn dashed, go through B and A and meet at P'. The
drawing must cheat a little: l and m meet, so their alternate angles differ by the angle at P. The code checks that
the half turn takes A to B and that M is the middle of AB and of PP'.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_apl import direction, full_line, kid, mark, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B, M = (-0.3, 1.0), (0.3, -1.0), (0.0, 0.0)
P = (5.0, 0.35)
Q = (-P[0], -P[1])


def half(p):
    return (2 * M[0] - p[0], 2 * M[1] - p[1])


assert half(A) == B and half(B) == A and half(P) == Q
assert abs((P[0] + Q[0]) / 2 - M[0]) < 1e-12 and abs((A[1] + B[1]) / 2 - M[1]) < 1e-12


@figure("s12-apl-half-turn", size=(WIDE, 1.9), alt="A transversal crosses two lines l and m at A and B, with M the middle of AB. The lines l and m are drawn meeting at a point P on the right. Their images under a half turn about M are dashed lines that meet at a point P prime on the left.")
def apl_half_turn(c):
    kid(c)
    dl, dm = direction(A, P), direction(B, P)
    full_line(c, A, dl, 1.2, 5.7, name="l", pos="below")
    full_line(c, B, dm, 1.2, 5.7, name="m", pos="above")
    full_line(c, B, dl + 180, 0.6, 5.0, color="muted", dash="dashed")
    full_line(c, A, dm + 180, 0.6, 5.0, color="muted", dash="dashed")
    full_line(c, A, direction(A, B), 0.5, 2.6, name="t", pos="below")
    mark(c, A, direction(A, B), dl, r=14)
    mark(c, B, direction(B, A), dm + 180, r=14)
    c.point(A, "A", pos="above left")
    c.point(B, "B", pos="below right")
    c.point(M, "M", pos="right")
    c.arc(M, 0.45, 100, 260, color="accent", arrow="->")
    c.point(P, "P", pos="above")
    c.point(Q, "P'", pos="below")
