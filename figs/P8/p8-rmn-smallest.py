"""P8, Chapter 6, fig:rmn-smallest. The law of sqrt(n) s_n(G) for Gaussian matrices of three sizes.

For n = 2, 10 and 100 the program draws 2000 matrices of independent N(0, 1) entries with a fixed seed. It draws the
three empirical distribution functions of sqrt(n) s_n, Edelman's limit 1 - exp(-x - x^2/2) and the bound 3.19 x of the
theorem. It checks that the functions for n = 10 and n = 100 are within 0.04 of the limit and that all are below the
bound.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

DIMS, RUNS = (2, 10, 100), 2000
rng = np.random.default_rng(5)
grid = np.linspace(0, 3, 121)
LIMIT = 1 - np.exp(-grid - grid**2 / 2)
SLOPE = 4 * math.sqrt(2 / math.pi)
assert math.isclose(SLOPE, 3.19, abs_tol=5e-3)
CDF = {}
for n in DIMS:
    s = np.array([math.sqrt(n) * np.linalg.svd(rng.standard_normal((n, n)), compute_uv=False)[-1] for _ in range(RUNS)])
    CDF[n] = np.mean(s[None, :] <= grid[:, None], axis=1)
    assert np.all(CDF[n] <= SLOPE * grid + 1e-12)
    assert np.max(np.abs(CDF[n] - LIMIT)) < (0.09 if n == 2 else 0.04)

ALT = ("Distribution functions over the axis from 0 to 3. The dotted, dashed and solid curves for n = 2, 10 and 100 "
       "rise from 0 to nearly 1 close to the thick grey limit curve. A straight line on the left is much steeper.")


@figure("p8-rmn-smallest", size=(0.85 * FULL, 1.9), aspect="auto", alt=ALT)
def smallest(c):
    c.axes(0, 3, 0, 1, xlabel=r"\varepsilon", ylabel="", xticks=[1, 2, 3], yticks=[0.5, 1], over=0.05)
    c.curve([(float(x), float(y)) for x, y in zip(grid, LIMIT)], color="light", width=4.0)
    for n, dash in zip(DIMS, ("dotted", "dashed", "solid")):
        c.curve([(float(x), float(y)) for x, y in zip(grid, CDF[n])], color="accent", width=0.9, dash=dash)
    c.segment((0, 0), (1 / SLOPE, 1), color="ink", width=0.9)
