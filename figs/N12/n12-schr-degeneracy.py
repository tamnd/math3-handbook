"""N12, Chapter 10, fig:schr-degeneracy. The degeneracies of the oscillator in R^3.

(a) The levels 2N + 3 of -Delta + |x|^2 on L^2(R^3) for N = 0, ..., 3, with one dot for each multi-index k with
|k| = N: 1, 3, 6, 10 dots. (b) The 10 multi-indices with |k| = 3 as the points (k_1, k_2) with k_1 + k_2 <= 3, and
k_3 = 3 - k_1 - k_2 written at each. The program counts the multi-indices and checks binom(N + 2, 2).
"""

from itertools import product
from math import comb

from mhb.figlib import FULL, figure

KS = {N: [k for k in product(range(N + 1), repeat=3) if sum(k) == N] for N in range(4)}
for N, ks in KS.items():
    assert len(ks) == comb(N + 2, 2) == (N + 1) * (N + 2) // 2
assert [len(KS[N]) for N in range(4)] == [1, 3, 6, 10]

ALT = ("Two panels. Left: four horizontal levels at heights 3, 5, 7, 9, carrying 1, 3, 6 and 10 dots, with "
       "these numbers written at the right. Right: a triangle of 10 dots at the points (k_1, k_2) with "
       "k_1 + k_2 <= 3, each marked with k_3 = 3 - k_1 - k_2, and the line k_1 + k_2 = 3 dashed.")


@figure("n12-schr-degeneracy", size=(FULL, 2.1), panels=2, aspect="auto", share=False, alt=ALT, ratios=(1.4, 1))
def degeneracy(a, b):
    a.axes(0, 6, 2, 10, xlabel="", ylabel="", xticks=(), yticks=[3, 5, 7, 9], origin=(0, 2), over=0.4)
    for N in range(4):
        e = 2 * N + 3
        m = len(KS[N])
        a.segment((0.3, e), (5.7, e), color="light", width=0.6)
        for i in range(m):
            a.point((3 + 0.5 * (i - (m - 1) / 2), e), color="series1", r=1.5)
        a.label((5.7, e), f"{m}", pos="right", size="scriptsize")
    b.axes(0, 3.4, 0, 3.4, xlabel="k_1", ylabel="k_2", xticks=[0, 1, 2, 3], yticks=[1, 2, 3], over=0.3)
    b.segment((0, 3), (3, 0), color="muted", width=0.5, dash="dashed")
    for k1, k2, k3 in KS[3]:
        b.point((k1, k2), color="series1", r=1.5)
        b.label((k1, k2), f"{k3}", pos="above right", size="scriptsize", color="series2", gap=2)
    a.caption = r"the levels $2N + 3$"
    b.caption = r"$|k| = 3$"
