"""P4, Chapter 9, fig:gpr-bridge. Four paths of Brownian motion on [0, 1] and their bridges, numpy seed 2.

The paths have 400 normal increments. Panel (b) draws B_t - t B_1 for the same paths. The bands are 1.96 standard
deviations, sqrt(t) in (a) and sqrt(t (1 - t)) in (b). The program checks that the bridges end at 0.
"""

import numpy as np

from _gpr import band, pts
from mhb.figlib import FULL, figure

N = 400
T = np.linspace(0, 1, N + 1)
B = np.concatenate([np.zeros((4, 1)), np.cumsum(np.random.default_rng(2).standard_normal((4, N)), axis=1)
                    / np.sqrt(N)], axis=1)
X = B - T * B[:, -1:]
assert np.abs(X[:, -1]).max() < 1e-12 and np.abs(B).max() < 2.4

ALT = ("(a) Four rough paths that start at 0 and spread, with a band that opens like a parabola on its side. (b) The "
       "same four paths after the subtraction of a line, so that each ends at 0. The band is an ellipse that closes "
       "at 0 and at 1.")


@figure("p4-gpr-bridge", size=(FULL, 2.2), panels=2, aspect="auto", alt=ALT)
def bridge(a, b):
    u = np.sin(np.linspace(0, np.pi / 2, 60)) ** 2
    for p, paths, sd, name in ((a, B, np.sqrt(u), "Brownian motion"), (b, X, np.sqrt(u * (1 - u)), "bridges")):
        p.axes(0, 1.04, -2.4, 2.4, xlabel="t", ylabel="B_t" if p is a else "X_t", xticks=[0, 0.5, 1],
               yticks=[-2, -1, 0, 1, 2], over=0.05, origin=(0, -2.4), zero="")
        p.region(band(u, -1.96 * sd, 1.96 * sd), color="muted", k=0.85)
        for i, x in enumerate(paths):
            p.curve(pts(T, x), color=f"series{i + 1}", width=0.6)
        p.caption = name
