"""S24, Chapter 6, fig:pmc-trochoids (03-pmc-cycloid.md).

A point at the distance d from the centre of a rolling wheel of radius r = 1 moves on x = t - d sin t,
y = 1 - d cos t. (a) d = 1/2, a reflector on a spoke: a wave that never touches the ground. (b) d = 3/2, a point on the
flange of a train wheel, which reaches below the rail: the curve has loops, and on each loop the point moves backward.
"""
import math

from mhb.figlib import WIDE, figure


def P(d, t):
    return (t - d * math.sin(t), 1 - d * math.cos(t))


# with d = 3/2 the x-coordinate decreases near t = 0: x(0.1) < x(0)
assert P(1.5, 0.1)[0] < P(1.5, 0)[0]
assert min(P(0.5, 0.1 * i)[1] for i in range(130)) >= 0.5 - 1e-12

ALT = ("Two panels, each with a ground line and two periods of a curve. Panel a: a smooth wave between the heights "
       "0.5 and 1.5, above the ground. Panel b: a curve between the heights -0.5 and 2.5 that makes a small loop below "
       "the ground at the start of each period.")


@figure("s24-pmc-trochoids", size=(WIDE, 1.5), panels=2, aspect="equal", alt=ALT)
def troch(a, b):
    n = 300
    for cv, d, cap in ((a, 0.5, r"$d = \tfrac{1}{2}$"), (b, 1.5, r"$d = \tfrac{3}{2}$")):
        cv.segment((-1.6, 0), (4 * math.pi + 1.6, 0), color="ink")
        cv.circle((0, 1), 1, color="muted")
        cv.circle((0, 1), d, color="muted", dash="dashed")
        cv.curve([P(d, -0.3 + (4 * math.pi + 0.6) * i / n) for i in range(n + 1)])
        cv.caption = cap
