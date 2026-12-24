"""P8, Chapter 11, fig:aps-low-rank. The share of the matrices of low rank that the least nuclear norm recovers.

For 12 x 12 matrices of rank r = 1 and 2 and m = 10, 15, 20, ... the program draws 40 products of Gaussian factors and 40
Gaussian measurement matrices with a fixed seed. It does at most 1,000 steps of the method of Douglas and Rachford, where the
first map lowers the singular values by 2, and counts the last points within 0.001 of the length of the matrix.
"""

import numpy as np

from mhb.figlib import FULL, figure

D, RUNS = 12, 40
rng = np.random.default_rng(15)


def share(r, m):
    x = np.matmul(rng.standard_normal((RUNS, D, r)), rng.standard_normal((RUNS, r, D)))
    q = np.linalg.qr(rng.standard_normal((RUNS, D * D, m)))[0]
    b = np.matmul(x.reshape(RUNS, 1, -1), q)
    z = np.zeros((RUNS, D, D))
    for _ in range(1000):
        u, w, v = np.linalg.svd(z)
        p = np.matmul(u * np.maximum(w - 2, 0)[:, None, :], v)
        y = (2 * p - z).reshape(RUNS, 1, -1)
        y = y - np.matmul(np.matmul(y, q) - b, q.transpose(0, 2, 1))
        y = y.reshape(RUNS, D, D)
        if np.linalg.norm(y - p, axis=(1, 2)).max() <= 1e-5:
            break
        z += y - p
    return float(np.mean(np.linalg.norm(y - x, axis=(1, 2)) <= 1e-3 * np.linalg.norm(x, axis=(1, 2))))


CURVES = {}
for r in (1, 2):
    CURVES[r] = []
    for m in range(10, 141, 5):
        done = len(CURVES[r]) >= 3 and all(v == 1 for _, v in CURVES[r][-3:])
        CURVES[r].append((float(m), 1.0 if done else share(r, m)))
    print(r, CURVES[r])
    freedom, bound = r * (24 - r), 3 * r * (24 - r)
    assert (freedom, bound) == ((23, 69) if r == 1 else (44, 132))
    assert all(v == 0 for m, v in CURVES[r] if m <= freedom) and all(v == 1 for m, v in CURVES[r] if m >= bound)

ALT = ("Two rising lines from 0 to 1, a solid one for the rank 1 and to its right a dashed one for the rank 2. Two thin vertical "
       "segments are at m = 23 and m = 44, each to the left of the rise of its line.")


@figure("p8-aps-low-rank", size=(0.8 * FULL, 1.8), aspect="auto", alt=ALT)
def low_rank(c):
    c.axes(10, 140, 0, 1.08, xlabel="m", ylabel="", xticks=[20, 40, 60, 80, 100, 120], yticks=[0.5, 1], origin=(10, 0),
           over=0.03, zero="")
    for r, dash in ((1, "solid"), (2, "dashed")):
        c.segment((r * (24 - r), 0), (r * (24 - r), 1), color="muted", width=0.7)
        c.curve(CURVES[r], color="accent", width=1.3, dash=dash)
