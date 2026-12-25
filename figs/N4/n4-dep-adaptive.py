"""N4, Chapter 4, fig:dep-adaptive. The steps of an adaptive solver on an orbit with a sharp turn.

The Kepler problem x'' = -x/|x|^3 in the plane, with the start (-1.8, 0) and the velocity (0, -1/3): an ellipse
of eccentricity 0.8 with one focus at the origin and period 2 pi. The solver is Adaptive of examples/N4/rk (the
Dormand-Prince pair, n4kit.adaptive) with the tolerance 10^-6 and the first step 0.1. It takes 46 steps over one
period and rejects 16. The steps range from 0.015 near the time pi, where the body passes the origin at the
distance 0.2, to 0.49 far from it. (a) The orbit with a dot at each accepted point. (b) The step sizes against
the time on a logarithmic scale, without the last step, which is cut short to end at 2 pi. The program checks
these numbers, that the error after one period is below 10^-4, and that the energy v^2/2 - 1/|x| stays within
10^-5 of -1/2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style
from n4kit import adaptive

E = 0.8
U0 = [-(1 + E), 0.0, 0.0, -math.sqrt((1 - E) / (1 + E))]


def kepler(t, u):
    x, y, vx, vy = u
    r3 = (x * x + y * y) ** 1.5
    return np.array([vx, vy, -x / r3, -y / r3])


TS, YS, REJ = adaptive(kepler, 0.0, 2 * math.pi, U0, 1e-6, 0.1)
HS = np.diff(TS)
assert (len(TS) - 1, REJ) == (46, 16)
assert 0.015 < HS.min() < 0.016 and abs(TS[np.argmin(HS)] - math.pi) < 0.05 and 0.48 < HS.max() < 0.5
assert np.max(np.abs(YS[-1] - U0)) < 1e-4
EN = 0.5 * (YS[:, 2] ** 2 + YS[:, 3] ** 2) - 1 / np.hypot(YS[:, 0], YS[:, 1])
assert np.max(np.abs(EN + 0.5)) < 1e-5
TH = np.linspace(0, 2 * math.pi, 400)
A, B = 1.0, math.sqrt(1 - E * E)
ELL = [(-E - A * math.cos(s), -B * math.sin(s)) for s in TH]
for p in YS[::5]:
    assert abs(((p[0] + E) / A) ** 2 + (p[1] / B) ** 2 - 1) < 1e-3

ALT = ("Two panels. Left: an ellipse with the origin near its right end, and dots on it at the points where the "
       "solver stops; the dots are far apart on the left part of the ellipse and crowd together where the curve "
       "turns sharply around the origin. Right: the step size against the time on a logarithmic scale; after a first "
       "step of 0.1 it is almost 0.5, drops to about 0.015 in the middle, at the time pi, and climbs back to almost "
       "0.5.")
H_IN = 2.3


@figure("n4-dep-adaptive", size=(FULL, H_IN), panels=2, aspect="auto", alt=ALT)
def adaptive_fig(a, b):
    a.view(-2.05, 0.55, -0.85, 0.85)
    a.segment((-1.95, 0), (0.45, 0), color="light", width=style.GRID)
    a.path(ELL, color="muted", width=style.CTRL, closed=True)
    for p in YS:
        a.point((float(p[0]), float(p[1])), r=1.4, color="accent")
    a.point((0.0, 0.0), r=1.2, hollow=True)
    a.caption = r"the orbit and the accepted points"
    lh = np.log10(HS)
    b.view(-0.5, 7.1, -2.25, 0.05)
    b.axes(0, 2 * math.pi, -2.0, -0.2, xlabel="t", ylabel="h", xticks=[math.pi, 2 * math.pi],
           xticklabels=[r"\pi", r"2\pi"], yticks=[-2, -1], yticklabels=[r"10^{-2}", r"10^{-1}"], origin=(0, -2.0),
           zero="")
    pts = [(float(t), float(v)) for t, v in zip(TS[:-2], lh[:-1])]
    b.path([q for p, r in zip(pts, pts[1:] + [(float(TS[-2]), 0.0)]) for q in (p, (r[0], p[1]))],
           color="accent", width=style.VECTOR)
    b.caption = r"the step sizes"
