"""N4, Chapter 7, fig:bvp-alternative. The problem y'' + y = g on [0, pi] with y(0) = y(pi) = 0.

The homogeneous problem has the solutions c sin t, so the alternative (thm:bvp-alternative) leaves two cases. For
g = cos t, with the integral of g sin t equal to 0, the solutions are y = (t/2) sin t + c sin t, one for each c. For
g = 1 the solutions of the equation with y(0) = 0 are y = 1 - cos t + c sin t, and all of them end at y(pi) = 2. The
program checks both families against the equation by second differences to 1e-6 and checks the end values.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

TS = np.linspace(0.0, math.pi, 301)
CS = [-1.0, -0.5, 0.0, 0.5, 1.0]


def ya(t, c):
    return t / 2 * math.sin(t) + c * math.sin(t)


def yb(t, c):
    return 1 - math.cos(t) + c * math.sin(t)


e = 1e-4
for c in CS:
    for t in TS[1:-1]:
        for y, g in ((ya, math.cos(t)), (yb, 1.0)):
            d2 = (y(t + e, c) - 2 * y(t, c) + y(t - e, c)) / e ** 2
            assert abs(d2 + y(t, c) - g) < 1e-6
    assert abs(ya(0, c)) < 1e-15 and abs(ya(math.pi, c)) < 1e-12
    assert abs(yb(0, c)) < 1e-15 and abs(yb(math.pi, c) - 2) < 1e-12
S = np.linspace(0.0, math.pi, 100001)
assert abs(float(np.trapezoid(np.cos(S) * np.sin(S), S))) < 1e-9
assert abs(float(np.trapezoid(np.sin(S), S)) - 2) < 1e-8

ALT = ("Two panels over t from 0 to pi. Left, for g = cos t: five curves start at 0 and all return to 0 at t = pi, "
       "so the problem has many solutions. Right, for g = 1: five curves start at 0 and all end at height 2 at "
       "t = pi, away from the required value 0, which is marked by a hollow circle, so the problem has no solution.")
H_IN = 2.0
COL = ["series1", "series2", "series3", "series4", "series5"]


def panel(c, y, cap):
    c.view(-0.3, 3.55, -1.15, 2.45)
    c.axes(0, 3.4, -1.0, 2.3, xlabel="t", ylabel="y", xticks=[math.pi / 2, math.pi], yticks=[-1, 1, 2],
           xticklabels=[r"\pi/2", r"\pi"], halo=True)
    for k, cc in enumerate(CS):
        c.path([(float(t), y(float(t), cc)) for t in TS], color=COL[k], width=style.VECTOR)
    c.caption = cap


@figure("n4-bvp-alternative", size=(FULL, H_IN), panels=2, aspect="auto", alt=ALT)
def alternative(a, b):
    panel(a, ya, r"$g = \cos t$")
    a.point((math.pi, 0.0), color="ink")
    panel(b, yb, r"$g = 1$")
    b.point((math.pi, 2.0), color="ink")
    b.point((math.pi, 0.0), color="ink", hollow=True, r=2.6)
