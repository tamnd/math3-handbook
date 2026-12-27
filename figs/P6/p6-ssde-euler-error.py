"""P6, Chapter 5, fig:ssde-euler-error. Strong errors of the schemes of Euler and Maruyama and of Milstein.

The computation of GBMErrors in examples/P6/sde with the seed 5, as in TestGBMErrors: geometric Brownian motion with
mu = 0.05, sigma = 0.2, S_0 = 100 and T = 1, 4000 paths, each of which reads the normals number 1024 p, ...,
1024 p + 1023 of SplitMix64 with the Box-Muller transform as increments on the grid with the step 2^-10, summed over
the coarser steps h = 2^-4, ..., 2^-10. On each step the scheme of Euler and Maruyama multiplies by
1 + mu h + sigma dB and the scheme of Milstein by 1 + mu h + sigma dB + sigma^2 (dB^2 - h)/2. The program checks the
table of ex:ssde-em-gbm and the slopes 0.499 and 1.003, and draws log2 of the errors against log2 h with the lines of
the slopes 1/2 and 1 through the errors at h = 2^-4.
"""

import math

import numpy as np
from mhb.figlib import figure

from _itof import normals

MU, SIGMA, S0, PATHS, FINE = 0.05, 0.2, 100.0, 4000, 1024
KS = list(range(4, 11))
W = math.sqrt(1 / FINE) * normals(5, PATHS * FINE).reshape(PATHS, FINE)
EXACT = S0 * np.exp(MU - SIGMA ** 2 / 2 + SIGMA * W.sum(axis=1))
EULER, MILSTEIN = [], []
for k in KS:
    n, h = 2 ** k, 2.0 ** -k
    db = W.reshape(PATHS, n, FINE // n).sum(axis=2)
    xe = S0 * np.prod(1 + MU * h + SIGMA * db, axis=1)
    xm = S0 * np.prod(1 + MU * h + SIGMA * db + 0.5 * SIGMA ** 2 * (db ** 2 - h), axis=1)
    EULER.append(math.sqrt(float(np.mean((xe - EXACT) ** 2))))
    MILSTEIN.append(math.sqrt(float(np.mean((xm - EXACT) ** 2))))

TABLE_E = (0.7643, 0.5431, 0.3763, 0.2678, 0.1898, 0.1363, 0.0954)
TABLE_M = (0.07282, 0.03645, 0.01806, 0.00904, 0.00449, 0.00225, 0.00113)
assert all(abs(e - t) < 2e-4 for e, t in zip(EULER, TABLE_E))
assert all(abs(m - t) < 2e-5 for m, t in zip(MILSTEIN, TABLE_M))


def slope(errors):
    x = np.array([-k * math.log(2) for k in KS])
    return float(np.polyfit(x, np.log(errors), 1)[0])


assert abs(slope(EULER) - 0.499) < 0.002 and abs(slope(MILSTEIN) - 1.003) < 0.002

PE = [(-k, round(math.log2(e), 4)) for k, e in zip(KS, EULER)]
PM = [(-k, round(math.log2(m), 4)) for k, m in zip(KS, MILSTEIN)]
assert -3.5 < PE[-1][1] < -3.3 and -10 < PM[-1][1] < -9.7 and -4 < PM[0][1] < -3.7

ALT = ("A plot on base-two logarithmic axes, the step h from 2 to the -10 up to 2 to the -4 across and the error "
       "upward. Seven filled dots, the errors of Euler and Maruyama, rise from about -3.4 to about -0.4 along a "
       "dashed line of slope one half. Seven hollow dots, the errors of Milstein, rise from about -9.8 to about "
       "-3.8 along a steeper dashed line of slope 1, so the gap between the two rows widens as h shrinks.")


@figure("p6-ssde-euler-error", size=(4.5, 2.4), aspect="auto", alt=ALT)
def euler_error(c):
    c.axes(-10.5, -3.5, -10.5, 0.5, xlabel=r"\log_2 h", ylabel=r"\log_2 e", xticks=[-10, -8, -6, -4],
           yticks=[-10, -8, -6, -4, -2, 0], over=0.3, origin=(-10.5, -10.5), zero="")
    for p0, s in ((PE[0], 0.5), (PM[0], 1.0)):
        c.path([(-10.3, round(p0[1] + s * (-10.3 - p0[0]), 4)), (-3.7, round(p0[1] + s * (-3.7 - p0[0]), 4))],
               color="muted", width=0.6, dash="dashed")
    for p in PE:
        c.point(p, color="series1", r=1.7)
    for p in PM:
        c.point(p, color="series2", r=1.7, hollow=True)
