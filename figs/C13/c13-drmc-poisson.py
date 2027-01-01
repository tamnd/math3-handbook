"""C13, Chapter 8, fig:drmc-poisson. The solution g of the Poisson equation for f(x) = x. Dashed: AR(1) with
rho = 0.9, g(x) = x/(1 - rho) = 10x. Solid: random walk Metropolis on N(0, 1) with the uniform step on [-1, 1], on the
grid of step 0.01 on [-7, 7] of NewGrid in examples/C13/drift (each of the 200 moves by a nonzero multiple of 0.01 in
[-1, 1] is proposed with the probability 0.005 and accepted with the probability min(1, pi(y)/pi(x)); a proposal off
the grid is rejected), with the series sum_n P^n f summed until the terms are below 10^-12. Dotted: the partial sums
sum_{n < N} P^n f for N = 5 and N = 20. Checked: the series takes 263 terms; g(1) = 7.766, g(2) = 18.42,
g(4) = 49.51 and pi(g^2 - (Pg)^2) = 16.26 as in Section 8.6; the partial sums increase with N and stay below g on
(0, 4]."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import WIDE, figure, style  # noqa: E402

import numpy as np  # noqa: E402

L, H, W = 7.0, 0.01, 100
N = int(round(2 * L / H)) + 1
X = -L + H * np.arange(N)
PI = np.exp(-X * X / 2)
PI /= PI.sum()
M = np.zeros((N, N))
for d in range(-W, W + 1):
    if d == 0:
        continue
    i = np.arange(max(0, -d), min(N, N - d))
    M[i, i + d] = 0.005 * np.minimum(1.0, PI[i + d] / PI[i])
M[np.arange(N), np.arange(N)] = 1 - M.sum(axis=1)

F = X - PI @ X
G = np.zeros(N)
T = F.copy()
PART = {}
IT = 0
while True:
    if IT in (5, 20):
        PART[IT] = G.copy()
    G += T
    if np.abs(T).max() < 1e-12:
        break
    T = M @ T
    IT += 1
PG = M @ G
SIG2 = PI @ (G * G - PG * PG)


def at(x):
    return G[int(round((x + L) / H))]


assert IT == 263, IT
assert abs(at(1) - 7.766) < 6e-4 and abs(at(2) - 18.42) < 6e-3 and abs(at(4) - 49.51) < 6e-3, (at(1), at(2), at(4))
assert abs(SIG2 - 16.26) < 6e-3, SIG2
SEL = (X > 0.005) & (X < 4.005)
assert np.all(PART[5][SEL] < PART[20][SEL]) and np.all(PART[20][SEL] < G[SEL])

ALT = ("Four curves against x from 0 to 4, all 0 at x = 0. The dashed line 10x ends at 40. The solid curve for random "
       f"walk Metropolis grows faster than linearly, through {at(2):.1f} at x = 2 to {at(4):.1f} at x = 4. Two dotted "
       f"curves lie below it: the partial sum with 5 terms ends near {PART[5][X.searchsorted(3.9999)]:.0f}, and the "
       f"one with 20 terms ends near {PART[20][X.searchsorted(3.9999)]:.0f}.")


@figure("c13-drmc-poisson", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def draw(cv):
    sy = 0.08
    cv.axes(0, 4, 0, 50 * sy, xlabel="x", ylabel="g(x)", xticks=[0, 1, 2, 3, 4], yticks=[10 * sy * k for k in range(6)],
            yticklabels=[str(10 * k) for k in range(6)], over=0.2, zero="")
    cv.curve([(0, 0), (4, 40 * sy)], color="series2", width=style.VECTOR, dash="dashed")
    sel = (X > -0.005) & (X < 4.005)
    for n in (5, 20):
        cv.curve(np.c_[X[sel], PART[n][sel] * sy], color="series1", width=style.CTRL, dash="dotted")
    cv.curve(np.c_[X[sel], G[sel] * sy], color="series1")
    cv.label((4, at(4) * sy), "g", pos="right", color="series1", size="footnotesize")
    cv.label((4, PART[20][X.searchsorted(3.9999)] * sy), "N = 20", pos="right", size="footnotesize")
    cv.label((4, PART[5][X.searchsorted(3.9999)] * sy), "N = 5", pos="right", size="footnotesize")
