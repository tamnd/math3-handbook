"""S24, Chapter 5, fig:fdx-tangent (02-fdx-reflection.md).

The parabola x^2 = 4y, its focus F = (0, 1) and its directrix y = -1. At P = (3, 9/4) the tangent has the slope 3/2
and passes through M = (3/2, 0), the midpoint of FD with D = (3, -1). It is the perpendicular bisector of FD, so it
halves the angle FPD. A ray coming straight down to P makes the same angle with the tangent as PF does, so it is
reflected to F.
"""
import math

from mhb.figlib import WIDE, figure

F, P, D = (0.0, 1.0), (3.0, 2.25), (3.0, -1.0)
M = ((F[0] + D[0]) / 2, (F[1] + D[1]) / 2)
assert M == (1.5, 0.0) and abs(2.25 - 1.5 * (3 - 1.5)) < 1e-12
assert abs(math.dist(P, F) - math.dist(P, D)) < 1e-12
# the tangent direction (2, 3) is perpendicular to FD = (3, -2)
assert 2 * 3 + 3 * (-2) == 0

ALT = ("The parabola x squared = 4y with the focus F at (0, 1) and the directrix y = -1. At the point P = (3, 2.25) "
       "the tangent line passes through M = (1.5, 0), the midpoint of the dashed segment from F to D = (3, -1). A ray "
       "comes straight down to P from above and is reflected to F. Arcs mark three equal angles at P: between the "
       "incoming ray and the tangent, between the tangent and PF, and between the tangent and PD.")


@figure("s24-fdx-tangent", size=(WIDE, 2.8), aspect="equal", alt=ALT)
def tangent(c):
    c.segment((-2.5, -1), (5.2, -1), color="ink", width=1.2)
    c.label((5.2, -1), r"\ell", pos="above")
    c.function(lambda x: x * x / 4, -2.5, 4.2, width=1.8)
    T0, T1 = (0.3, -1.8), (4.6, 4.65)
    c.segment(T0, T1, color="ink")
    c.segment(F, D, color="muted", dash="dashed")
    c.segment(P, D, color="muted", dash="dashed")
    c.arrow((3, 4.6), P, color="ink")
    c.arrow(P, F, color="ink")
    c.angle(P, T1, (3, 4.6), r=14)
    c.angle(P, F, T0, r=14)
    c.angle(P, T0, D, r=18)
    c.right_angle(M, P, D)
    c.point(F, "F", pos="above left", color="accent")
    c.point(P, "P", pos="right")
    c.point(D, "D", pos="below")
    c.point(M)
    c.label(M, "M", pos=-72, gap=8.5)   # in the gap under M, clear of the curve and the dashed line
