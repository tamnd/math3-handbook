"""P8, Chapter 11, fig:aps-isometry. Extreme singular values over all small sets of columns of a Gaussian matrix.

One 400 x 40 matrix of N(0, 1) entries is drawn with a fixed seed. For m = 20, 30, ..., 400 the program takes the first
m rows and computes the largest and the smallest singular value of A_J / sqrt(m) over all sets J of 1, 2 and 3 columns.
It checks that a larger s gives values farther from 1.
"""

from itertools import combinations

import numpy as np

from mhb.figlib import FULL, figure

A = np.random.default_rng(14).standard_normal((400, 40))
CURVES = {}
for s in (1, 2, 3):
    sets = np.array(list(combinations(range(40), s)))
    low, high = [], []
    for m in range(20, 401, 10):
        gram = A[:m].T @ A[:m] / m
        w = np.linalg.eigvalsh(gram[sets[:, :, None], sets[:, None, :]])
        low.append((float(m), float(np.sqrt(w[:, 0].min()))))
        high.append((float(m), float(np.sqrt(w[:, -1].max()))))
    CURVES[s] = (low, high)
    print(s, low[0], high[0], low[-1], high[-1])
for s in (1, 2):
    for k in range(len(CURVES[1][0])):
        assert CURVES[s + 1][0][k][1] < CURVES[s][0][k][1] < 1 < CURVES[s][1][k][1] < CURVES[s + 1][1][k][1]
assert 0 < CURVES[3][0][0][1] and CURVES[3][1][0][1] < 2.1

ALT = ("Three lines above and three lines below a dotted horizontal line at the height 1. All six come nearer to it when m grows from 20 to "
       "400. The solid lines for s = 1 are the nearest ones, then the dashed ones, then the dotted ones.")


@figure("p8-aps-isometry", size=(0.75 * FULL, 1.9), aspect="auto", alt=ALT)
def isometry(c):
    c.axes(20, 400, 0, 2, xlabel="m", ylabel="", xticks=[100, 200, 300, 400], yticks=[0.5, 1, 1.5, 2], origin=(20, 0),
           over=0.03, zero="")
    c.segment((20, 1), (400, 1), color="ink", width=0.7, dash="dotted")
    for s, dash in ((1, "solid"), (2, "dashed"), (3, "dotted")):
        for part in CURVES[s]:
            c.curve(part, color="accent", width=1.1, dash=dash)
