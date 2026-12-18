"""P3, Chapter 4, fig:slaw-kronecker. Kronecker's lemma on one path of the harmonic series with signs.

With the seed 3 of Python's random, fair signs eps_k for k <= 10^5, the partial sums u_n = sum_{k<=n} eps_k / k with
u_0 = 0, and the running averages v_n = (u_0 + ... + u_{n-1}) / n. Panel (a) draws u_n (solid) and v_n (dashed)
against log10 n. Panel (b) draws the weights 1/n that v_n gives to u_0, ..., u_{n-1} for n = 10 and n = 40.
The program checks the identity (eps_1 + ... + eps_n) / n = u_n - v_n at every n, and that |u_n - v_n| < 0.01
at n = 10^5.
"""

import math
import random

from mhb.figlib import FULL, figure

N = 10 ** 5
rng = random.Random(3)
GRID = sorted({int(round(10 ** (e / 40))) for e in range(201)})
u, tot, signs = 0.0, 0.0, 0
U, V = [], []
gi = 0
for n in range(1, N + 1):
    tot += u                      # u_0 + ... + u_{n-1}
    e = 1 if rng.random() < 0.5 else -1
    signs += e
    u += e / n
    v = tot / n
    assert abs(signs / n - (u - v)) < 1e-9
    if n == GRID[gi]:
        U.append((math.log10(n), u))
        V.append((math.log10(n), v))
        gi += 1
assert abs(U[-1][1] - V[-1][1]) < 0.01
LIM = U[-1][1]
lo = min(min(y for _, y in U), min(y for _, y in V))
hi = max(max(y for _, y in U), max(y for _, y in V))
Y0, Y1 = math.floor(lo * 2) / 2, math.ceil(hi * 2) / 2

ALT = ("Two panels. (a) Against log10 n from 0 to 5, a solid curve of the partial sums and a dashed curve of their "
       f"running average; both move at first and then meet near {LIM:.2f}. (b) Two step functions of k: height "
       "0.1 for k from 0 to 9, and height 0.025 for k from 0 to 39, then 0.")


@figure("p3-slaw-kronecker", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def kronecker(a, b):
    a.axes(0, 5.2, Y0, Y1, xlabel=r"\log_{10} n", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[Y0, Y1],
           origin=(0, Y0), over=0.08)
    a.curve(U, color="accent", width=0.9)
    a.curve(V, color="series2", width=0.9, dash="dashed")
    a.label((5.0, LIM), r"u_n", pos="above", size="footnotesize", color="accent")
    a.caption = r"$u_n$ and $\frac1n \sum_{k<n} u_k$"
    b.axes(0, 50, 0, 0.12, xlabel="k", ylabel="", xticks=[10, 20, 30, 40], yticks=[0.025, 0.1],
           yticklabels=["0.025", "0.1"], origin=(0, 0), over=0.01)
    b.path([(0, 0.1), (10, 0.1), (10, 0), (48, 0)], color="accent", width=0.9)
    b.path([(0, 0.025), (40, 0.025), (40, 0)], color="series2", width=0.9)
    b.label((10, 0.1), "n = 10", pos="right", size="footnotesize", color="accent")
    b.label((40, 0.025), "n = 40", pos="above right", size="footnotesize", color="series2")
    b.caption = r"the weights $1/n$ on $u_0, \ldots, u_{n-1}$"
