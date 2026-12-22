"""P4, Chapter 9, fig:gpr-kernels. Three simulated paths on [0, 3] for each of four covariance functions, numpy seed 9.

The covariances are min(s, t), exp(-|s - t|), exp(-(s - t)^2 / (2 l^2)) with l = 1/2, and exp(-2 sin^2(pi (s - t)) /
l^2) with l = 1, at 181 times. Each panel uses the same three rows of normal numbers. The program checks that the
factors reproduce the matrices and that the periodic paths repeat with the period 1.
"""

import math

import numpy as np

from _gpr import factor, matrix, pts
from mhb.figlib import FULL, figure

KERNELS = [
    (r"$\min(s, t)$", lambda s, t: min(s, t)),
    (r"$e^{-|s - t|}$", lambda s, t: math.exp(-abs(s - t))),
    (r"squared exponential, $\ell = \frac12$", lambda s, t: math.exp(-2 * (s - t) ** 2)),
    (r"periodic, $\ell = 1$", lambda s, t: math.exp(-2 * math.sin(math.pi * (s - t)) ** 2)),
]
T = np.linspace(0, 3, 181)
Z = np.random.default_rng(9).standard_normal((3, len(T)))
PATHS = []
for _, k in KERNELS:
    K = matrix(k, T)
    L = factor(K, 1e-9)
    assert np.abs(L @ L.T - K).max() < 1e-8
    PATHS.append([L @ z for z in Z])
assert all(np.abs(x[60:] - x[:-60]).max() < 2e-3 for x in PATHS[3])
TOP = max(np.abs(x).max() for p in PATHS for x in p)
EDGE = math.ceil(2 * TOP + 0.2) / 2
assert EDGE <= 6

if __name__ == "__main__":
    print("largest value", TOP)

ALT = ("Four panels with three paths each on [0, 3]. (a) Rough paths that start at 0 and spread. (b) Rough paths that "
       "move around 0 with no trend. (c) Smooth waves without a fixed period. (d) Smooth waves, each of which "
       "repeats itself with the period 1.")


@figure("p4-gpr-kernels", size=(FULL, 3.4), panels=4, cols=2, aspect="auto", alt=ALT)
def kernels(*panels):
    for p, (name, _), paths in zip(panels, KERNELS, PATHS):
        p.axes(0, 3.1, -EDGE, EDGE, xlabel="t", ylabel="X_t", xticks=[0, 1, 2, 3], yticks=[-2, 0, 2], over=0.1,
               origin=(0, -EDGE), zero="")
        for i, x in enumerate(paths):
            p.curve(pts(T, x), color=f"series{i + 1}", width=0.8)
        p.caption = name
