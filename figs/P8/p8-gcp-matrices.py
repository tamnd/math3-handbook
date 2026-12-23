"""P8, Chapter 8, fig:gcp-matrices. Extreme singular values of Gaussian matrices with 100 columns.

For m = 100, 200, ..., 1300 the program draws one m x 100 Gaussian matrix with a fixed seed. It checks that s_1 and s_n
lie between sqrt(m) - 10 - 3 and sqrt(m) + 10 + 3, the interval of the text for m = 1000, and draws them with the bounds
for the means.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 100
rng = np.random.default_rng(21)
DATA = []
for m in range(100, 1301, 100):
    s = np.linalg.svd(rng.standard_normal((m, N)), compute_uv=False)
    assert math.sqrt(m) - 13 < s[-1] < s[0] < math.sqrt(m) + 13
    DATA.append((m, float(s[0]), float(s[-1])))
assert np.allclose([math.sqrt(1000) - 10, math.sqrt(1000) + 10], [21.6, 41.6], atol=0.05)
assert 1 - 2 * math.exp(-4.5) >= 0.97

ALT = ("Two solid curves that rise with m, from 0 to about 27 and from 20 to about 47, with a dashed curve in the middle. Dots for "
       "the largest singular values are close to the upper curve and mostly a little below it. Dots for the smallest "
       "ones are close to the lower curve and mostly a little above it.")


@figure("p8-gcp-matrices", size=(0.85 * FULL, 2.0), aspect="auto", alt=ALT)
def matrices(c):
    c.axes(0, 1350, 0, 48, xlabel="m", ylabel="", xticks=[500, 1000], yticks=[10, 20, 30, 40], over=0.03)
    grid = np.linspace(100, 1350, 126)
    for shift, col, dash in ((10, "accent", "solid"), (-10, "accent", "solid"), (0, "muted", "dashed")):
        c.curve([(float(m), math.sqrt(m) + shift) for m in grid], color=col, width=1.0, dash=dash)
    for m, top, low in DATA:
        c.point((m, top), color="ink", r=1.6)
        c.point((m, low), color="ink", r=1.6)
