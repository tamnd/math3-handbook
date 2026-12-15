"""N1, Chapter 13, fig:num-trapezoid. The trapezoidal rule for the integral of 1/x over [1, 2], and its error weight.

(a) and (b) The trapezoids of T_2 and T_4 under the graph of 1/x; the chords lie above the convex graph, so
T_2 = 0.70833 and T_4 = 0.69702 are both larger than ln 2 = 0.69315. (c) The weight w(t) = (t - c)(t - d)/2 of the
error formula on one panel [c, d], here [0, 1]: it is at most 0 and its integral is -h^3/12 = -1/12. The program
computes the sums with fractions and checks them and the integral of w.
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure, style


def f(x):
    return 1 / x


def trap(n):
    h = F(1, n)
    return h * (F(1, 2) * (1 + F(1, 2)) + sum(1 / (1 + k * h) for k in range(1, n)))


assert trap(2) == F(17, 24) and trap(4) == F(1171, 1680)
assert abs(float(trap(2)) - 0.70833) < 1e-5 and abs(float(trap(4)) - 0.69702) < 1e-5
assert float(trap(4)) > math.log(2)
# the integral of t(t - 1)/2 over [0, 1] is (1/3 - 1/2)/2 = -1/12
assert (F(1, 3) - F(1, 2)) / 2 == F(-1, 12)

ALT = ("Three panels. Left and middle: the graph of 1 over x from 1 to 2, with two and then four shaded trapezoids "
       "under it; the top edges of the trapezoids lie a little above the curve. Right: a parabola that opens upward, "
       "zero at both ends of a panel and below the axis between them, with the region between it and the axis "
       "shaded.")


@figure("n1-trapezoid", size=(FULL, 1.9), panels=3, share=False, aspect="auto", ratios=(1, 1, 0.9), alt=ALT)
def trapezoid(a, b, c):
    for cv, n in ((a, 2), (b, 4)):
        cv.axes(0.8, 2.15, 0, 1.15, xlabel="x", ylabel="", xticks=[1, 1.5, 2], yticks=[0.5, 1], origin=(0.8, 0),
                zero="")
        xs = [1 + k / n for k in range(n + 1)]
        cv.region([(xs[0], 0)] + [(x, f(x)) for x in xs] + [(xs[-1], 0)], color="accent")
        for x in xs:
            cv.segment((x, 0), (x, f(x)), color="accent", width=style.CONSTR)
        cv.polyline([(x, f(x)) for x in xs], color="accent", width=style.VECTOR)
        cv.function(f, 0.9, 2.1, color="ink", width=style.CURVE)
        cv.caption = f"$T_{n}$"
    c.axes(-0.15, 1.25, -0.16, 0.08, xlabel="t", ylabel="", xticks=[0, 1], yticks=(), xticklabels=["c", "d"], origin=(-0.15, 0),
           zero="")
    ts = [k / 60 for k in range(61)]
    c.region([(t, t * (t - 1) / 2) for t in ts], color="accent")
    c.curve([(t, t * (t - 1) / 2) for t in ts], color="accent")
    c.label((0.5, -0.125), "w", pos="below", color="accent", size="footnotesize")
    c.caption = "$w(t) = (t - c)(t - d)/2$"
