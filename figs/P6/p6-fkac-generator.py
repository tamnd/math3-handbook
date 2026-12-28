"""P6, Chapter 12, fig:fkac-generator. One step of a diffusion: the drift and the normal spread.

One path of dX = -X dt + dB from 1.5 on [0, 2], by the scheme of Euler and Maruyama with 2000 steps and the normals of
SplitMix64 with the seed 120 (examples/P6/feynmankac). At the time 0.5 the arrow goes from X_{0.5} = 0.7874 to
X_{0.5} - X_{0.5} h, the drift of one step of length h = 0.25, and the curve on its right is the normal density of the
step X_{0.5} - X_{0.5} h + sqrt(h) Z, with the standard deviation sqrt(h) = 0.5, drawn sideways from the vertical
through the tip of the arrow.
"""

import math

import numpy as np
from mhb.figlib import WIDE, figure

from _fkac import gauss, normals, thin

N, T, X0, H = 2000, 2.0, 1.5, 0.25
DT = T / N
Z = normals(120, N)
X = [X0]
for k in range(N):
    X.append(X[-1] - X[-1] * DT + math.sqrt(DT) * Z[k])
X = np.array(X)
TIMES = np.linspace(0, T, N + 1)
AT = float(X[500])
TIP = AT - AT * H
SCALE = 0.5   # the width of the sideways density, in units of time per unit of density

assert abs(AT - 0.7874) < 5e-5 and abs(X.min() - 0.2940) < 5e-5 and abs(X.max() - 2.2203) < 5e-5
assert abs(TIP - 0.5906) < 5e-5
EARLY = int(np.argmax(X[:201]))   # the first peak, before the time 0.2
assert 1.95 < X[EARLY] < 2.1 and 0.02 < TIMES[EARLY] < 0.1
assert 0.3 < TIMES[int(np.argmin(X))] < 0.5 and 1.3 < TIMES[int(np.argmax(X))] < 1.5 and 0.4 < X[-1] < 0.6

ALT = ("A ragged path over the times from 0 to 2 that starts at 1.5, rises to about 2.0 near the time 0.05, falls to "
       "about 0.3 near the time 0.4, climbs to about 2.2 near the time 1.4 and ends near 0.5. At the time 0.5 a dot on "
       "the path at the height 0.79 starts a short arrow that goes down and right to the height 0.59 at the time 0.75. "
       "From a dashed vertical line through the tip of the arrow, a bell curve opens to the right, with its peak at the "
       "height of the tip and its tails from about -0.9 to about 2.1.")


@figure("p6-fkac-generator", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def generator(c):
    c.axes(0, 2, -1, 2.4, xlabel="t", ylabel="", xticks=[0.5, 1, 1.5, 2], yticks=[-1, 1, 2], over=0.06,
           zero="0")
    c.curve(thin(TIMES, X, 400), color="series1", width=0.6)
    ys = np.linspace(TIP - 1.5, TIP + 1.5, 121)
    c.helper((0.5 + H, round(TIP - 1.5, 4)), (0.5 + H, round(TIP + 1.5, 4)))
    c.curve([(round(0.5 + H + SCALE * float(gauss(y, TIP, H)), 4), round(float(y), 4)) for y in ys],
            color="series2", width=1.0)
    c.arrow((0.5, round(AT, 4)), (0.5 + H, round(TIP, 4)), color="ink", width=0.8)
    c.point((0.5, round(AT, 4)), color="ink", r=1.4)
