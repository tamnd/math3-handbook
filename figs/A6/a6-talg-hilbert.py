"""A6, Chapter 8, fig:talg-hilbert. The ranks of T^k, S^k and Lambda^k of R^2 for k = 0, ..., 4.

Grouped bars: for each k a bar for T^k (2^k), for S^k (k + 1) and for Lambda^k (binomial(2, k)), in the colours
series1, series2 and series3, each with its value on top. The program takes the values from the power series
1/(1 - 2t), 1/(1 - t)^2 and (1 + t)^2 by multiplying truncated series, and checks them against the formulas.
"""

from math import comb

from mhb.figlib import FULL, figure

K = 5


def mul(p, q):
    return [sum(p[i] * q[k - i] for i in range(k + 1)) for k in range(K)]


GEOM1 = [1] * K
T = [2 ** k for k in range(K)]
S = mul(GEOM1, GEOM1)
L = mul([1, 1] + [0] * (K - 2), [1, 1] + [0] * (K - 2))
assert mul(T, [1, -2] + [0] * (K - 2)) == [1] + [0] * (K - 1)
assert S == [k + 1 for k in range(K)] and L == [comb(2, k) for k in range(K)]

ALT = ("A bar chart with five groups, for k equal to 0 to 4. Each group has three bars: T k with the heights 1, 2, "
       "4, 8 and 16, S k with 1, 2, 3, 4 and 5, and Lambda k with 1, 2, 1, 0 and 0. Each bar has its value on top. "
       "A key names the three colours.")

SERIES = [("T^k", T, "series1"), ("S^k", S, "series2"), (r"\Lambda^k", L, "series3")]
H, BW = 0.16, 0.36


@figure("a6-talg-hilbert", size=(FULL, 2.4), alt=ALT)
def hilbert(c):
    c.segment((-0.3, 0), (K * 1.5 - 0.2, 0), color="muted", width=0.5)
    for k in range(K):
        x0 = 1.5 * k
        for j, (_, vals, color) in enumerate(SERIES):
            x = x0 + BW * j
            v = vals[k]
            if v:
                c.polygon([(x, 0), (x + BW * 0.85, 0), (x + BW * 0.85, H * v), (x, H * v)], fill=color,
                          color=color, width=0.4)
            c.label((x + BW * 0.42, H * v), str(v), pos="above", size="scriptsize")
        c.label((x0 + BW * 1.45, 0), f"k = {k}", pos="below", size="scriptsize", color="muted")
    for j, (name, _, color) in enumerate(SERIES):
        y = H * 16 - 0.45 * j
        c.polygon([(0.0, y - 0.1), (0.25, y - 0.1), (0.25, y + 0.1), (0.0, y + 0.1)], fill=color, color=color,
                  width=0.4)
        c.label((0.25, y), name, pos="right", size="footnotesize")
