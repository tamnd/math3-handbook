"""N1, Chapter 17, fig:ode-logistic. Solutions of the logistic equation y' = y(1 - y).

With r = K = 1, eq:ode-logistic-solution gives y(t) = 1 / (1 + (1/y0 - 1) e^(-t)). The figure draws it for
y0 = 0.02, 0.1, 0.5, 1.5 and 2 on [0, 8], with the dashed lines y = 1 and y = 1/2. A solution with y0 < 1/2
crosses 1/2 at t* = ln(1/y0 - 1), where its slope y(1 - y) is largest. The method: the program checks the
formula against y' = y(1 - y) with a central difference, checks t* = 3.89 for y0 = 0.02, and the value
y(4) = 0.858486 for y0 = 0.1 that the text gives.
"""

import math

from mhb.figlib import WIDE, figure, style

Y0S = (0.02, 0.1, 0.5, 1.5, 2)


def sol(y0):
    return lambda t: 1 / (1 + (1 / y0 - 1) * math.exp(-t))


for y0 in Y0S:
    f = sol(y0)
    assert abs(f(0) - y0) < 1e-15
    for k in range(1, 80):
        t, d = k / 10, 1e-5
        assert abs((f(t + d) - f(t - d)) / (2 * d) - f(t) * (1 - f(t))) < 1e-7
TS = math.log(1 / 0.02 - 1)
assert round(TS, 2) == 3.89 and abs(sol(0.02)(TS) - 0.5) < 1e-12
assert round(sol(0.1)(4), 6) == 0.858486

ALT = ("Five curves on [0, 8]. The three that start at 0.02, 0.1 and 0.5 rise and level off at the dashed line y = "
       "1, the first two of them in the shape of an S; the curve from 0.02 crosses the dashed line y = 1/2 at t = "
       "3.89. The two that start at 1.5 and 2 fall to the line y = 1.")


@figure("n1-logistic", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def logistic(c):
    t0, t1, y0, y1 = 0, 8, 0, 2.1
    c.axes(t0, t1, y0, y1, xlabel="t", ylabel="y", xticks=[1, 2, 3, 5, 6, 7], yticks=[0.5, 1, 1.5, 2])
    c.segment((t0, 1), (t1, 1), color="muted", width=style.CTRL, dash="dashed")
    c.segment((t0, 0.5), (t1, 0.5), color="muted", width=style.CTRL, dash="dashed")
    for y in Y0S:
        col = "accent" if y == 0.02 else "ink"
        w = style.CURVE if y == 0.02 else style.VECTOR
        c.function(sol(y), t0, t1, n=200, color=col, width=w)
    c.point((TS, 0.5), r=1.8, color="accent")
    c.helper((TS, 0), (TS, 0.5))
    c.label((TS, 0), "3.89", pos="below", size="footnotesize")
    c.label((t1, 1), "K", pos="right", size="footnotesize")
    c.label((t1, 0.5), "K/2", pos="right", size="footnotesize")
