"""P1, Chapter 8, fig:ce-bvn-regression. The line of conditional means of a bivariate normal pair.

800 points of a standard bivariate normal pair with the correlation rho = 0.6, from a fixed seed: X = U and
Y = 0.6 U + 0.8 V for independent standard normal U, V. The line y = 0.6 x of the conditional means (colour), the
diagonal y = x (dashed), and at x = 1.5 the conditional density of Y, the normal density with the mean 0.9 and the
standard deviation 0.8, drawn sideways. The program checks the sample correlation and the mean of Y for X near 1.5.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style

RHO = 0.6
SD = math.sqrt(1 - RHO ** 2)
assert abs(SD - 0.8) < 1e-12
rng = np.random.default_rng(2026)
U, V = rng.standard_normal(800), rng.standard_normal(800)
X, Y = U, RHO * U + SD * V
assert abs(np.corrcoef(X, Y)[0, 1] - RHO) < 0.06
near = Y[np.abs(X - 1.5) < 0.3]
assert len(near) > 20 and abs(near.mean() - 0.9) < 0.3
KEEP = (np.abs(X) < 3.2) & (np.abs(Y) < 3.2)
X0, MU, WIDTH = 1.5, RHO * 1.5, 1.3  # WIDTH: the length of the peak of the sideways density, in units of x

ALT = ("An oval cloud of 800 points tilted upward. A coloured line through the origin with the slope 0.6 runs "
       "through the middle of each vertical strip of the cloud; a dashed diagonal y = x is steeper. At x = 1.5 a "
       "bell curve lies on its side, centred at y = 0.9.")


@figure("p1-bivariate-normal-regression", size=(WIDE, 3.0), aspect="equal", alt=ALT)
def bvn(c):
    c.axes(-3.2, 3.2, -3.2, 3.2, xlabel="x", ylabel="y", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[-3, -2, -1, 0, 1, 2, 3],
           origin=(-3.2, -3.2), zero="")
    for x, y in zip(X[KEEP], Y[KEEP]):
        c.point((x, y), color="muted", r=0.55)
    c.segment((-3.2, -3.2), (3.2, 3.2), color="ink", width=style.VECTOR, dash="dashed")
    c.segment((-3.2, -RHO * 3.2), (3.2, RHO * 3.2), color="accent", width=style.CURVE)
    ys = np.linspace(MU - 2.6, MU + 2.6, 120)
    dens = np.exp(-((ys - MU) / SD) ** 2 / 2)
    c.segment((X0, MU - 2.6), (X0, MU + 2.6), color="ink", width=style.GRID)
    c.path([(X0 + WIDTH * d, y) for y, d in zip(ys, dens)], color="ink", width=style.VECTOR)
    c.point((X0, MU), color="accent", r=1.8)
    c.label((3.2, 3.2), "y = x", pos="right", size="footnotesize")
    c.label((3.2, RHO * 3.2), "y = 0.6x", pos="right", size="footnotesize", color="accent")
    c.label((X0 + WIDTH, MU), r"N(0.9, 0.8^2)", pos="right", size="scriptsize")
