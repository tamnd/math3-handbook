"""P6, Chapter 12, fig:fkac-langevin. A Langevin path samples the double well.

(a) The double well U(x) = (x^2 - 1)^2 on [-2, 2], with the minima at -1 and 1 and the barrier U(0) = 1 as dots.
(b) The histogram, in bins of width 0.1 and as a density, of the 2 * 10^6 points after the start of the path of
Langevin (examples/P6/feynmankac) with the seed 125: dX = -U'(X) dt + sqrt(2) dB from 0 by the scheme of Euler and
Maruyama with the step 0.005, and the Gibbs density e^{-U}/Z with Z = 1.9737 by Simpson's rule on [-3, 3]. The
program checks Z, the Gibbs mean 0.8327 of x^2, and the time mean 0.8270 of X^2 and the fraction 0.5215 of points
above 0 of ex:fkac-double-well.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _fkac import bars, curve, langevin


def U(x):
    return (x * x - 1) ** 2


GRID = np.linspace(-3, 3, 6001)
SIMPSON = np.where(np.arange(6001) % 2 == 1, 4.0, 2.0)
SIMPSON[0] = SIMPSON[-1] = 1.0
Z = float((SIMPSON * np.exp(-U(GRID))).sum() * 0.001 / 3)
M2 = float((SIMPSON * GRID ** 2 * np.exp(-U(GRID))).sum() * 0.001 / 3) / Z
PATH = langevin(125, 0.0, 0.005, 2000000)[1:]
EDGES = np.linspace(-2.3, 2.3, 47)
HEIGHTS = np.histogram(PATH, EDGES)[0] / (len(PATH) * 0.1)

assert abs(Z - 1.9737) < 5e-5 and abs(M2 - 0.8327) < 5e-5
assert abs((PATH ** 2).mean() - 0.8270) < 5e-5 and abs((PATH > 0).mean() - 0.5215) < 5e-5
assert -2.3 < PATH.min() and PATH.max() < 2.3 and HEIGHTS.max() < 0.6

ALT = ("Two panels. The first one shows a W-shaped curve over x from -2 to 2, with the height 9 at both ends, two "
       "dots at the bottoms at x = -1 and x = 1 on the height 0, and a dot on the hump at x = 0 at the height 1. "
       "The second one shows a histogram with two humps near -1 and 1, each about 0.5 high, and a dip near 0, with a "
       "smooth curve of the same shape over it.")


@figure("p6-fkac-langevin", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def langevin_well(a, b):
    a.axes(-2, 2, 0, 9, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[1, 5, 9], over=0.25, zero="0",
           origin=(0, 0))
    a.curve(curve(U, -2, 2, 300), color="series1", width=1.0)
    a.points([(-1, 0), (1, 0), (0, 1)], color="ink", r=1.4)
    b.axes(-2.3, 2.3, 0, 0.6, xlabel="x", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[0.25, 0.5], over=0.06,
           zero="", origin=(-2.3, 0))
    bars(b, EDGES, [round(float(y), 4) for y in HEIGHTS], color="series1")
    b.curve(curve(lambda x: math.exp(-U(x)) / Z, -2.3, 2.3, 300), color="series2", width=1.0)
