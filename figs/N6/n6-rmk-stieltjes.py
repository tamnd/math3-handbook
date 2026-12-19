"""N6, Chapter 12, fig:rmk-stieltjes. A positive functional on C[0, 1] and the increasing function that it gives, as in
N3.

The functional is Lambda f = int_0^1 2x f(x) dx + f(1/2)/2. For t in [0, 1) and n >= 1 the ramp h_{t,n} of N3 is 1 on
[0, t], 0 for x >= t + 1/n and linear between. The values Lambda(h_{t,n}) decrease in n to alpha(t) = mu([0, t]) =
t^2 for t < 1/2 and t^2 + 1/2 for 1/2 <= t < 1, with alpha(1) = Lambda(1) = 3/2. The figure draws Lambda(h_{t,n})
against t for n = 4 and n = 16 and the graph of alpha, with a filled dot at (1/2, 3/4) and a hollow dot at (1/2, 1/4)
for the jump of size 1/2.

The integrals are computed by the midpoint rule with 4000 cells. The program checks that Lambda(h_{t,4}) >=
Lambda(h_{t,16}) >= alpha(t) at every t of the grid, and that Lambda(h_{t,16}) - alpha(t) < 0.2 at the grid points t
with |t - 1/2| > 1/16.
"""

import numpy as np

from mhb.figlib import FULL, figure

M = 4000
XM = (np.arange(M) + 0.5) / M


def ramp(t, n):
    return lambda x: np.clip(1 - n * (x - t), 0, 1)


def lam(f):
    return float((2 * XM * f(XM)).sum() / M + 0.5 * f(np.array([0.5]))[0])


def alpha(t):
    return t * t + (0.5 if t >= 0.5 else 0.0)


TS = np.linspace(0, 0.995, 400)
L4 = [lam(ramp(t, 4)) for t in TS]
L16 = [lam(ramp(t, 16)) for t in TS]
AL = [alpha(t) for t in TS]
assert all(a >= b - 1e-9 and b >= c - 1e-4 for a, b, c in zip(L4, L16, AL))
assert all(b - c < 0.2 for t, b, c in zip(TS, L16, AL) if abs(t - 0.5) > 1 / 16)

ALT = ("The graph of an increasing function alpha on the interval from 0 to 1. It follows a parabola, jumps by one "
       "half at the point one half, and then follows the parabola again. Two smoother curves lie above it, the "
       "lower one closer to it.")


@figure("n6-rmk-stieltjes", size=(FULL, 1.9), aspect="auto", alt=ALT)
def stieltjes(a):
    a.axes(0, 1, 0, 1.5, xlabel="t", ylabel="", xticks=[0.5, 1], xticklabels=[r"\tfrac12", "1"],
           yticks=[0.5, 1, 1.5], yticklabels=[r"\tfrac12", "1", r"\tfrac32"], over=0.08)
    a.path(list(zip(TS, L4)), color="series1", width=0.8)
    a.path(list(zip(TS, L16)), color="series2", width=0.8)
    left = [(t, t * t) for t in np.linspace(0, 0.5, 120)]
    right = [(t, t * t + 0.5) for t in np.linspace(0.5, 1, 120)]
    a.path(left, color="ink", width=1.2)
    a.path(right, color="ink", width=1.2)
    a.point((0.5, 0.25), color="ink", hollow=True, r=1.9)
    a.point((0.5, 0.75), color="ink", r=1.9)
    a.point((1, 1.5), color="ink", r=1.9)
    a.label((0.86, alpha(0.86)), r"\alpha", pos="below right", size="footnotesize")
    a.label((0.2, L4[80]), r"n = 4", pos="above left", size="footnotesize")
    a.label((0.33, L16[133]), r"n = 16", pos="below right", size="footnotesize")
