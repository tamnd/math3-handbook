"""N11, Chapter 6, fig:esc-freezing. A coefficient with a root at 0, its frozen value, and the two solutions.

The equation is (a u')' = 0 on (-1/2, 1/2) with u = x at the ends, so u' = c/a. The program checks that the two
solutions agree at the ends and that their distance is less than 0.4 R.
"""

import math

from mhb.figlib import FULL, figure

R, N = 0.5, 400


def a(x):
    return 1 + 0.8 * math.copysign(math.sqrt(abs(x)), x)


XS = [-R + 2 * R * i / N for i in range(N + 1)]
U = [0.0]
for P, Q in zip(XS, XS[1:]):
    U.append(U[-1] + (Q - P) / a((P + Q) / 2))
C = 2 * R / U[-1]
U = [-R + C * v for v in U]
assert abs(U[-1] - R) < 1e-12 and 0.15 < max(abs(p - q) for p, q in zip(U, XS)) < 0.4 * R

ALT = ("(a) The coefficient rises from 0.43 at the left end to 1.57 at the right end, with a vertical tangent at the "
       "point (0, 1); a dashed horizontal line has the height 1. (b) The solution is a curve above the dashed "
       "straight line between the same end points.")


@figure("n11-esc-freezing", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.axes(-R, R, 0, 1.6, xlabel="x", ylabel="a", origin=(-R, 0), xticks=[-0.5, 0, 0.5],
             xticklabels=["-R", "0", "R"], yticks=[1], over=0.08)
    one.segment((-R, 1), (R, 1), color="muted", width=0.9, dash="dashed")
    ts = [-1 + i / 60 for i in range(121)]
    one.path([(math.copysign(t * t, t) * R, a(math.copysign(t * t, t) * R)) for t in ts], color="accent", width=1.3)
    two.axes(-R, R, -R, R, xlabel="x", ylabel="", origin=(-R, -R), xticks=[-0.5, 0, 0.5],
             xticklabels=["-R", "0", "R"], yticks=[-0.5, 0, 0.5], yticklabels=["-R", "0", "R"], over=0.07)
    two.segment((-R, -R), (R, R), color="muted", width=0.9, dash="dashed")
    two.path(list(zip(XS, U)), color="accent", width=1.3)
    two.label((-0.12, 0.17), "u", pos="center", size="footnotesize")
