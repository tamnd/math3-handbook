"""P6, Chapter 7, fig:girs-cameron-martin. A shift of Brownian motion by a function of the Cameron-Martin space.

(a) A Brownian path B on [0, 1] with 1000 steps, from SplitMix64 with the seed 751 (grey), the function
h(t) = sin(pi t) (dashed) and B + h (solid). (b) The density exp(pi g - pi^2/4) of eq:girs-cameron-martin as a function
of g = int_0^1 cos(pi s) dB_s, for -1.5 <= g <= 1.5. The program checks ||h||_H^2 = pi^2/2 by the trapezoid rule, and
that the density is 1 at g = pi/4.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _girs import curve, paths, thin

STEPS = 1000
TIMES = np.linspace(0, 1, STEPS + 1)
B = paths(751, 1, STEPS, 1.0)[0]
H = np.sin(math.pi * TIMES)
DH2 = (math.pi * np.cos(math.pi * TIMES)) ** 2
NORM2 = float(((DH2[:-1] + DH2[1:]) / 2).sum() / STEPS)


def density(g):
    return math.exp(math.pi * g - math.pi ** 2 / 4)


assert abs(NORM2 - math.pi ** 2 / 2) < 1e-4 and abs(density(math.pi / 4) - 1) < 1e-12
assert -1.2 < B.min() and B.max() < 0.1 and (B + H).max() < 1.1

ALT = ("Two panels. The first one shows, on the time interval from 0 to 1, a grey random path that starts at 0 and "
       "wanders down to about -1, a dashed arch that rises from 0 to 1 at the time one half and comes back to 0, and "
       "a solid random path, their sum, which follows the arch with the same small wiggles as the grey path. The "
       "second one shows a curve that is close to 0 on the left and rises steeply to about 9 at the right end, the "
       "graph of an exponential.")


@figure("p6-girs-cameron-martin", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def cameron_martin(a, b):
    a.axes(0, 1, -1.2, 1.1, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-1, 1], over=0.09, zero="")
    a.path(thin(TIMES, B, 300), color="muted", width=0.45)
    a.path([(round(float(t), 4), round(float(y), 4)) for t, y in zip(TIMES[::10], H[::10])], color="ink",
           width=0.7, dash="dashed")
    a.path(thin(TIMES, B + H, 300), color="series1", width=0.6)
    b.axes(-1.5, 1.5, 0, 9.8, xlabel="g", ylabel="", xticks=[-1, 1], yticks=[1, 5, 9], over=0.1,
           origin=(0, 0), zero="0")
    b.curve(curve(density, -1.5, 1.5, 300), color="series1", width=1.0)
