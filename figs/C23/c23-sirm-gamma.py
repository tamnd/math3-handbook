"""C23, Chapter 4, fig:sirm-gamma. The infected fraction 1 - R0^(-1/(1+v)) at which an epidemic stops growing
when the susceptibility has a gamma law with mean 1 and variance v (cor:sirm-gamma), against R0 in [1, 5], for
v = 0 (equal people, dashed), 0.5, 1 and 2.

The program checks the table of sec:sirm-heterogeneity: the thresholds and the final sizes, the roots in (0, 1)
of (1 - z)^v (1 + v R0 z) = 1, for R0 = 2.5.
"""

import math

from mhb.figlib import figure


def threshold(r0, v):
    return 1 - r0 ** (-1 / (1 + v))


def final(r0, v):
    if v == 0:
        z = 1.0
        for _ in range(1000000):
            nz = 1 - math.exp(-r0 * z)
            if z - nz < 1e-15:
                return nz
            z = nz
        return z
    z = 1.0
    for _ in range(10000000):
        nz = 1 - (1 + v * r0 * z) ** (-1 / v)
        if z - nz < 1e-15:
            return nz
        z = nz
    return z


TABLE = ((0, 0.6, 0.8926), (0.5, 0.4571, 0.7247), (1, 0.3675, 0.6), (2, 0.2632, 0.4417))
for v, h, z in TABLE:
    assert abs(threshold(2.5, v) - h) < 5e-5 and abs(final(2.5, v) - z) < 5e-5, v
    assert abs((1 - final(2.5, v)) ** v * (1 + v * 2.5 * final(2.5, v)) - 1) < 1e-9 or v == 0
GRID = [1 + k / 100 for k in range(0, 401)]
VS = ((0.5, "series1"), (1, "series2"), (2, "series3"))

ALT = ("R0 from 1 to 5 across, infected fraction from 0 to 1 up. Four curves start at 0 at R0 = 1 and rise. The "
       "dashed curve for equal people reaches 0.8 at R0 = 5. The curves for the variances 0.5, 1 and 2 lie lower, in "
       "this order, and reach 0.66, 0.55 and 0.42 at R0 = 5.")


@figure("c23-sirm-gamma", size=(0.7 * 5.3, 2.2), aspect="auto", alt=ALT)
def gamma(c):
    c.axes(1, 5.2, 0, 1.0, xlabel="R_0", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[0.5, 1], over=0.08)
    c.curve([(r, threshold(r, 0)) for r in GRID], color="muted", dash="dashed")
    c.label((5, threshold(5, 0)), "v = 0", pos="above left", size="footnotesize", color="muted")
    for v, col in VS:
        c.curve([(r, threshold(r, v)) for r in GRID], color=col)
        c.label((5, threshold(5, v) - 0.025), "v = %g" % v, pos="below left", size="footnotesize", color=col)
