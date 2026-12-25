"""N11, Chapter 11, fig:eql-slope. The best planes at a boundary point of the unit disc for the wire g = x_1^2.

At the angle a the plane l+ has the number k = 1 - cos 2a, and l- has -(1 + cos 2a). The program checks the order on
the circle and the slopes 2 sin a and 2 cos a.
"""

import math

from mhb.figlib import FULL, figure

A = math.pi / 3


def plane(k, s, a=A):
    """The affine function at the point of the circle with the angle a + s."""
    return math.cos(a) ** 2 - math.sin(2 * a) * math.sin(s) + k * (1 - math.cos(s))


UP, DOWN = 1 - math.cos(2 * A), -1 - math.cos(2 * A)
S = [math.pi * i / 180 for i in range(-180, 181)]
for s in S:
    G = math.cos(A + s) ** 2
    assert plane(DOWN, s) <= G + 1e-12 and G <= plane(UP, s) + 1e-12
assert abs(math.hypot(math.sin(2 * A), UP) - 2 * math.sin(A)) < 1e-12
assert abs(math.hypot(math.sin(2 * A), DOWN) - 2 * math.cos(A)) < 1e-12

ALT = ("Two pictures. (a) Over the interval from -1 to 1, a horizontal line, a steep line and between them a "
       "parabola. All three meet at the right end. (b) Over the angle, the wave of the wire between two larger "
       "waves. All three touch at one marked point.")


@figure("n11-eql-slope", size=(FULL * 0.95, 2.3), panels=2, aspect="auto", alt=ALT)
def draw(one, two):
    one.axes(-1.1, 1.2, -1.1, 1.3, xlabel="x_1", ylabel="", xticks=[-1, 1], yticks=(), zero="", over=0.1)
    x = [-1 + i / 50 for i in range(101)]
    one.segment((-1, 1), (1, 1), color="ink", width=1.1)
    one.segment((0, -1), (1, 1), color="ink", width=1.1)
    one.path([(a, (1 + a * a) / 2) for a in x], color="accent", width=1.6)
    for a in (-1, 1):
        one.segment((a, 0), (a, 1), color="muted", width=0.5, dash="dotted")
        one.point((a, 1), color="ink", r=2)
    one.label((-0.5, 1), "l^+", pos="above")
    one.label((0.3, -0.4), "l^-", pos="right")
    one.label((-0.55, 0.65), "u", pos="below", color="accent")
    lo, hi = A - math.pi, A + math.pi
    two.axes(lo, hi, -1.0, 3.6, xlabel=r"\theta", ylabel="", xticks=[A, math.pi], xticklabels=[r"\theta_0", r"\pi"],
             yticks=(), zero="0", over=0.25)
    two.path([(A + s, plane(UP, s)) for s in S], color="ink", width=1.1)
    two.path([(A + s, plane(DOWN, s)) for s in S], color="ink", width=1.1)
    two.path([(A + s, math.cos(A + s) ** 2) for s in S], color="accent", width=1.6)
    two.segment((A, 0), (A, 0.25), color="muted", width=0.5, dash="dotted")
    two.point((A, 0.25), color="ink", r=2)
    two.label((A - 1.9, plane(UP, -1.9)), "l^+", pos="above right")
    two.label((A + 1.9, plane(DOWN, 1.9)), "l^-", pos="below left")
    two.label((math.pi, 1), "g", pos="above", color="accent")
