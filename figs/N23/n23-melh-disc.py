"""N23, Chapter 11, fig:melh-disc. The integral of (sin t/t) J_0(rt) over (0, infinity) as a function of r.

It is pi/2 for r <= 1 and arcsin(1/r) for r >= 1. The program checks this with the factor exp(-a t) for a = 0.05 and the closed form
of the integral, which is the integral of 1/sqrt((a - iu)^2 + r^2) over 0 < u < 1, real part, and lets a tend to 0.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def value(r):
    return math.pi / 2 if r <= 1 else math.asin(1 / r)


def damped(r, a, m=20000):
    return math.fsum((1 / cmath.sqrt((a - 1j * (k + 0.5) / m) ** 2 + r * r)).real for k in range(m)) / m


for _r in (0.4, 0.8, 1.5, 2.0, 3.0):
    assert abs(damped(_r, 1e-3) - value(_r)) < 0.004
assert abs(value(2) - math.pi / 6) < 1e-15 and value(4) - 0.25 < 0.003

ALT = ("A curve for r from 0 to 4. It is level at one half of pi from 0 to 1. At 1 it turns down with a vertical tangent, and it "
       "falls to about 0.25 at 4. A dotted curve, one over r, comes from above, passes 1 at r = 1 below the solid curve and "
       "joins the solid curve more and more.")


@figure("n23-melh-disc", size=(FULL * 0.85, 2.2), aspect="auto", alt=ALT)
def disc(c):
    c.axes(0, 4.1, 0, 2, xlabel="r", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1, 1.5], over=0.12)
    c.function(lambda r: 1 / r, 0.5, 4, n=200, color="series2", width=1.0, dash="dotted")
    pts = [(0, math.pi / 2), (1, math.pi / 2)] + [(1 + 3 * (k / 200) ** 3, value(1 + 3 * (k / 200) ** 3)) for k in range(1, 201)]
    c.curve(pts, color="series1", width=1.5)
    c.label((0.45, math.pi / 2), r"\tfrac\pi2", pos="below", size="footnotesize", color="series1", gap=4)
    c.label((1.6, value(1.6)), r"\arcsin \tfrac1r", pos="above right", size="footnotesize", color="series1", gap=4)
    c.label((0.62, 1 / 0.62), r"\tfrac1r", pos="above right", size="footnotesize", color="series2", gap=3)
