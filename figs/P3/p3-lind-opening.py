"""P3, Chapter 7, fig:lind-opening. The number of cycles of a random permutation against the normal law.

The number K_n of cycles of a uniform random permutation of n elements is a sum of independent indicators I_k with
P(I_k = 1) = 1/k. The program computes its exact law by adding one indicator at a time, as alg:lind-cycles does.
Panel (a) draws the law of K_1000 as bars of width 1, against the normal density with the mean H_1000 = 7.4855 and
the standard deviation s_1000 = 2.4169. Panel (b) draws, for n = 10^1, 10^1.5, ..., 10^5, the exact distance
d_n = sup |P(K_n <= x) - Phi((x - H_n)/s_n)| (dots) and the Lyapunov ratio
rho_n = sum_k E|I_k - 1/k|^3 / s_n^3 (circles). The program checks d_n at the powers of 10 against the table of
ex:lind-cycles-clt.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def cycle_law(n, size=160):
    p = np.zeros(size)
    p[0] = 1.0
    for k in range(1, n + 1):
        q = 1.0 / k
        p[1:] = p[1:] * (1 - q) + p[:-1] * q
        p[0] *= 1 - q
    return p


def moments(n):
    k = np.arange(1, n + 1, dtype=float)
    h = float(np.sum(1 / k))
    s = math.sqrt(float(np.sum(1 / k - 1 / k**2)))
    r = float(np.sum((1 / k) * (1 - 1 / k) * ((1 - 1 / k) ** 2 + (1 / k) ** 2))) / s**3
    return h, s, r


def distance(p, m, s):
    f, d = 0.0, 0.0
    for k, q in enumerate(p):
        z = Phi((k - m) / s)
        d = max(d, abs(f - z))
        f += q
        d = max(d, abs(f - z))
    return d


H, S, _ = moments(1000)
LAW = cycle_law(1000)
assert abs(H - 7.4855) < 5e-5 and abs(S - 2.4169) < 5e-5
assert abs(LAW.sum() - 1) < 1e-12

LOGS = [1 + j / 2 for j in range(9)]
D, R = [], []
for lg in LOGS:
    n = round(10**lg)
    h, s, r = moments(n)
    D.append(distance(cycle_law(n), h, s))
    R.append(r)
assert [round(D[j], 5) for j in (0, 2, 4, 6, 8)] == [0.18195, 0.13141, 0.10574, 0.08946, 0.08]
assert all(D[j] > D[j + 1] for j in range(8))

ALT = ("Two panels. (a) Bars of the law of the number of cycles for n = 1000, from 1 to 18, with their top near 8, "
       "and a dashed normal bell that follows them closely. (b) Two falling rows of points against log10 n from 1 "
       "to 5: the distance from the normal law falls from 0.18 to 0.08, and the Lyapunov ratio falls from 0.56 "
       "to 0.29.")


@figure("p3-lind-opening", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(0, 19, 0, 0.18, xlabel="k", ylabel="", xticks=[5, 10, 15], yticks=[0.05, 0.1, 0.15], origin=(0, 0),
           over=0.02)
    for k in range(1, 19):
        q = float(LAW[k])
        box = [(k - 0.5, 0), (k - 0.5, q), (k + 0.5, q), (k + 0.5, 0)]
        a.region(box, color="series1")
        a.path(box, color="series1", width=0.5)
    a.function(lambda x: math.exp(-((x - H) / S) ** 2 / 2) / (S * math.sqrt(2 * math.pi)), 0.5, 18.5, n=301,
               color="ink", width=0.7, dash="dashed")
    a.caption = r"the law of $K_{1000}$"
    b.axes(0.8, 5.2, 0, 0.6, xlabel=r"\log_{10} n", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[0.2, 0.4],
           origin=(0.8, 0), over=0.05)
    for lg, d, r in zip(LOGS, D, R):
        b.point((lg, d), color="series1", r=1.3)
        b.point((lg, r), color="series2", r=1.3, hollow=True)
    b.label((3.25, (D[4] + D[5]) / 2), r"d_n", pos="below", size="footnotesize", color="series1")
    b.label((3.25, (R[4] + R[5]) / 2), r"\rho_n", pos="above", size="footnotesize", color="series2")
    b.caption = "distance and Lyapunov ratio"
