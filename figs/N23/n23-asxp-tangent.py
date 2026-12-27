"""N23, Chapter 5, fig:asxp-tangent. The graphs of tan x and 1/x for 0 < x < 11, and the solutions of x tan x = 1.

The program finds the solution x_n in (n pi, n pi + pi/2) for n = 0, 1, 2, 3 by bisection of x sin x - cos x. It compares them
with 0.860334, 3.425618, 6.437298 and 9.529334, and checks that x_n - n pi decreases and is less than 1/(n pi) for n > 0.
"""

import math

from mhb.figlib import FULL, figure


def root(n):
    a, b = n * math.pi, n * math.pi + math.pi / 2
    sign = (-1) ** n
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if sign * (m * math.sin(m) - math.cos(m)) < 0 else (a, m)
    return a


ROOTS = [root(n) for n in range(4)]
assert all(abs(p - q) < 1e-6 for p, q in zip(ROOTS, (0.860334, 3.425618, 6.437298, 9.529334)))
GAPS = [x - n * math.pi for n, x in enumerate(ROOTS)]
assert GAPS == sorted(GAPS, reverse=True) and all(GAPS[n] < 1 / (n * math.pi) for n in (1, 2, 3))

LOW, HIGH = -1.6, 2.6
ALT = ("Four rising branches of the tangent between dashed vertical lines, and the falling curve 1/x, which comes near "
       "to the axis. The curve crosses each branch once above the axis, at 0.86, 3.43, 6.44 and 9.53. Hollow "
       "dots on the axis are at pi, 2 pi and 3 pi, and the crossings are closer and closer to them on the right side.")


@figure("n23-asxp-tangent", size=(FULL * 0.85, 2.6), aspect="auto", alt=ALT)
def tangent(c):
    c.axes(0, 11.4, LOW, HIGH, xlabel="x", ylabel="", xticks=(),
           yticks=[-1, 1, 2], over=0.2, zero="")
    for n in range(4):
        c.segment(((n + 0.5) * math.pi, LOW), ((n + 0.5) * math.pi, HIGH), color="muted", width=0.5, dash="dashed")
        lo = n * math.pi + (math.atan(LOW) if n else 0)
        hi = n * math.pi + math.atan(HIGH)
        c.polyline([(lo + (hi - lo) * i / 80, math.tan(lo + (hi - lo) * i / 80)) for i in range(81)], color="series1",
                   width=1.1)
    c.function(lambda x: 1 / x, 1 / HIGH, 11, color="series2", width=1.1)
    for n in (1, 2, 3):
        c.point((n * math.pi, 0), color="ink", hollow=True, r=1.8)
        c.label((n * math.pi, 0), r"\pi" if n == 1 else rf"{n}\pi", pos="below right", size="footnotesize", gap=4)
    for n, x in enumerate(ROOTS):
        c.point((x, 1 / x), color="ink", r=1.8)
        c.label((x, 1 / x), f"x_{n}", pos="right" if n == 0 else "above left", size="footnotesize", gap=4)
