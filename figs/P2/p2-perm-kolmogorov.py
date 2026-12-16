"""P2, Chapter 8, fig:perm-kolmogorov (07-perm-ks.md). Simulated sqrt(n) D_n against Kolmogorov's limit law.

5000 samples of n = 50 uniform values (numpy generator, seed 87). For each sorted sample u_(1) < ... < u_(n),
D_n = max_i max(i/n - u_(i), u_(i) - (i-1)/n), the exact formula of thm:perm-ks-distribution-free with F_0(x) = x.
The steps are the empirical distribution function of the 5000 values of sqrt(n) D_n; the dashed curve is
K(t) = 1 - 2 sum_{k>=1} (-1)^{k-1} e^{-2 k^2 t^2} (eq:perm-kolmogorov), summed to k = 100. The program checks
K(1.36) = 0.9505 and that the two functions differ by less than 0.05 everywhere (the gap is 0.038, an effect of the finite n).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

N, R = 50, 5000
U = np.sort(np.random.default_rng(87).uniform(size=(R, N)), axis=1)
I = np.arange(1, N + 1)
D = np.maximum(I / N - U, U - (I - 1) / N).max(axis=1) * math.sqrt(N)
T = np.sort(D)


def K(t):
    if t <= 0.2:
        return 0.0
    return 1 - 2 * sum((-1) ** (k - 1) * math.exp(-2 * k * k * t * t) for k in range(1, 101))


assert abs(K(1.36) - 0.9505) < 5e-5
GAP = max(max(abs((j + 1) / R - K(t)), abs(j / R - K(t))) for j, t in enumerate(T))
assert GAP < 0.05, GAP

ALT = ("An S-shaped staircase of 5000 small steps, the empirical distribution function of simulated values of "
       "root n times D_n, rising from 0 near t = 0.4 to 1 near t = 2. A dashed smooth curve, Kolmogorov's limit, "
       "lies on it almost everywhere, a little to its right in the middle.")


@figure("p2-perm-kolmogorov", size=(FULL, 2.1), aspect="auto", alt=ALT)
def kol(a):
    a.axes(0, 2.2, 0, 1, xlabel="t", ylabel="", xticks=[0.5, 1, 1.36, 1.5, 2], xticklabels=["0.5", "1", "", "1.5", "2"],
           yticks=[0.25, 0.5, 0.75, 1], over=0.1)
    pts = [(0, 0)]
    step = 25
    for j in range(0, R, step):
        pts.append((float(T[j]), (j + 1) / R))
    pts.append((float(T[-1]), 1.0))
    pts.append((2.2, 1.0))
    a.polyline(pts, color="accent", width=style.VECTOR)
    a.function(K, 0, 2.2, color="ink", width=style.VECTOR, dash="dashed")
    a.segment((1.36, 0), (1.36, 0.95), color="muted", width=style.GRID)
    a.label((1.36, 0.3), r"1.36", pos="right", size="scriptsize")
