"""P8, Chapter 11, fig:aps-success. The share of the sparse vectors that the least l1 norm recovers.

For n = 200, s = 5, 10, 20 and m = 10, 15, 20, ... the program draws 50 vectors with s nonzero N(0, 1) coordinates and 50
Gaussian matrices with a fixed seed. It does at most 1,000 steps of the method of Douglas and Rachford and counts the
last points within 0.001|x| of x. It also computes the least value over tau of s(1 + tau^2) + (n - s) E(|g| - tau)_+^2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N, RUNS = 200, 50
rng = np.random.default_rng(13)


def least_bound(s):
    def f(tau):
        tail, density = math.erfc(tau / math.sqrt(2)), math.exp(-tau * tau / 2) / math.sqrt(2 * math.pi)
        return s * (1 + tau * tau) + (N - s) * ((1 + tau * tau) * tail - 2 * tau * density)
    return min(f(k / 1000) for k in range(5000))


def share(s, m):
    x = np.zeros((RUNS, N))
    for row in x:
        row[rng.permutation(N)[:s]] = rng.standard_normal(s)
    q = np.linalg.qr(rng.standard_normal((RUNS, N, m)))[0]
    b = np.einsum("knm,kn->km", q, x)
    z = np.zeros((RUNS, N))
    for _ in range(1000):
        p = np.sign(z) * np.maximum(np.abs(z) - 1, 0)
        v = 2 * p - z
        r = np.matmul(v[:, None, :], q)[:, 0, :] - b
        y = v - np.matmul(q, r[:, :, None])[:, :, 0]
        if np.linalg.norm(y - p, axis=1).max() <= 1e-5:
            break
        z += y - p
    return float(np.mean(np.linalg.norm(y - x, axis=1) <= 1e-3 * np.linalg.norm(x, axis=1)))


CURVES, BOUNDS = {}, {}
for s, printed in ((5, 24.6), (10, 40.8), (20, 65.8)):
    BOUNDS[s] = least_bound(s)
    assert math.isclose(BOUNDS[s], printed, abs_tol=0.05)
    CURVES[s] = []
    for m in range(10, 111, 5):
        done = len(CURVES[s]) >= 3 and all(v == 1 for _, v in CURVES[s][-3:])
        CURVES[s].append((float(m), 1.0 if done else share(s, m)))
    print(s, CURVES[s])
    assert CURVES[s][0][1] == 0 and CURVES[s][-1][1] == 1
    middle = next(m for m, v in CURVES[s] if v >= 0.5)
    assert abs(middle - BOUNDS[s]) < 6

ALT = ("Three rising lines from 0 to 1. The solid line for s = 5 rises near m = 25, the dashed one for s = 10 near m = 40 and "
       "the dotted one for s = 20 near m = 65. A thin vertical segment crosses each of them near its middle.")


@figure("p8-aps-success", size=(0.8 * FULL, 1.8), aspect="auto", alt=ALT)
def success(c):
    c.axes(10, 110, 0, 1.08, xlabel="m", ylabel="", xticks=[20, 40, 60, 80, 100], yticks=[0.5, 1], origin=(10, 0),
           over=0.03, zero="")
    for s, dash in ((5, "solid"), (10, "dashed"), (20, "dotted")):
        c.segment((BOUNDS[s], 0), (BOUNDS[s], 1), color="muted", width=0.7)
        c.curve(CURVES[s], color="accent", width=1.3, dash=dash)
