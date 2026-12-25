"""G4, Chapter 5, fig:vff-bracket-gap.

Two panels. (a) The fields X = d/dx and Y = x d/dy of the plane, and the path from p = (0.3, 0.2) that follows X,
then Y, then -X, then -Y, each for the time t = 0.8. The path ends at p + (0, t^2), above p: the gap is
t^2 [X, Y](p) with [X, Y] = d/dy, with no error term for these fields. (b) For the rotation fields L_x and L_y of
R^3 at the point (0.3, -0.5, 0.7), the size of the gap of the four flows against t, on logarithmic scales; the
points lie on a line of slope 2, as the gap is t^2 [L_x, L_y] + O(t^3).

The program follows the four flows of (a) in closed form and checks that the gap is (0, t^2). For (b) it integrates
the flows by the classical Runge-Kutta method with 100 steps each, checks that gap / t^2 tends to
[L_x, L_y](p) = -L_z(p) with an error that halves with t, and that the slope between the first and the last point is
2 to 0.05.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = 0.8
P = np.array([0.3, 0.2])
LEGS = [P]
LEGS.append(LEGS[-1] + np.array([T, 0]))
LEGS.append(LEGS[-1] + np.array([0, T * LEGS[-1][0]]))
LEGS.append(LEGS[-1] - np.array([T, 0]))
LEGS.append(LEGS[-1] - np.array([0, T * LEGS[-1][0]]))
assert np.allclose(LEGS[-1] - P, [0, T * T])


def rot(a):
    a = np.asarray(a, float)
    return lambda x: np.cross(a, x)


def flow(F, x, t, n=100):
    h = t / n
    for _ in range(n):
        k1 = F(x)
        k2 = F(x + h / 2 * k1)
        k3 = F(x + h / 2 * k2)
        k4 = F(x + h * k3)
        x = x + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return x


LX, LY, LZ = rot([1, 0, 0]), rot([0, 1, 0]), rot([0, 0, 1])
Q = np.array([0.3, -0.5, 0.7])
BR = -LZ(Q)
TS = [0.2 / 2 ** k for k in range(6)]
GAPS, ERRS = [], []
for t in TS:
    g = flow(LY, flow(LX, flow(LY, flow(LX, Q, t), t), -t), -t) - Q
    GAPS.append(np.linalg.norm(g))
    ERRS.append(np.linalg.norm(g / t ** 2 - BR))
for e0, e1 in zip(ERRS, ERRS[1:]):
    assert 0.4 < e1 / e0 < 0.6
SLOPE = (math.log10(GAPS[0]) - math.log10(GAPS[-1])) / (math.log10(TS[0]) - math.log10(TS[-1]))
assert abs(SLOPE - 2) < 0.05, SLOPE
COL = ["series1", "series2", "series1", "series2"]
ALT = ("Two panels. On the left, a path of four arrows in the plane: right, then up, then left, then down a shorter "
       "distance, so that it ends well above its start; a black arrow from the start to the end of the path, longer "
       "than the last arrow of the path, shows the gap. On the right, six points on a straight line of slope 2 in a "
       "log-log plot of the gap against the time.")


@figure("g4-vff-bracket-gap", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def bracket_gap(a, b):
    a.view(-0.15, 1.5, -0.1, 1.5)
    for i in range(6):
        for j in range(6):
            x, y = 0.05 + 0.25 * i, 0.05 + 0.25 * j
            a.arrow((x, y), (x, y + 0.12 * x), color="light", width=0.5)
    for k in range(4):
        a.arrow(LEGS[k], LEGS[k + 1], color=COL[k], width=1.0)
    a.arrow(P, LEGS[-1], color="ink", width=0.9)
    a.point(P, "p", pos="below")
    a.label((LEGS[0] + LEGS[1]) / 2, "X", pos="below", color="series1", size="footnotesize")
    a.label((LEGS[1] + LEGS[2]) / 2, "Y", pos="right", color="series2", size="footnotesize")
    a.label((LEGS[2] + LEGS[3]) / 2, "-X", pos="above", color="series1", size="footnotesize")
    a.label((LEGS[3] + LEGS[4]) / 2, "-Y", pos="right", color="series2", size="footnotesize")
    a.label((P + LEGS[-1]) / 2, "t^2[X, Y]", pos="left", size="footnotesize")
    lx = [math.log10(t) for t in TS]
    ly = [math.log10(g) for g in GAPS]
    b.view(-2.45, -0.35, -5.1, -1.0)
    b.axes(-2.3, -0.6, -4.9, -1.4, xlabel=r"\log_{10} t", ylabel=r"\log_{10} |\mathrm{gap}|",
           xticks=[-2, -1], yticks=[-4, -3, -2], origin=(-2.3, -4.9), zero="")
    c = ly[-1] - 2 * lx[-1]
    x0 = max(-2.3, -2.3 + (-4.9 - (c - 4.6)) / 2)   # the dashed line starts where it enters the axes
    b.segment((x0, c + 2 * x0), (-0.6, c - 1.2), color="muted", width=0.5, dash="dashed")
    for x, y in zip(lx, ly):
        b.point((x, y), color="series1", r=1.6)
    b.label((-1.1, c - 2.2), r"\text{slope } 2", pos="below right", size="footnotesize")
