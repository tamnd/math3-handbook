"""T4, Chapter 12, fig:bsdm-opening.

The logarithm of P_E(X), the product of N_p/p over the primes p <= X of good reduction, against log log X, for
the 21 bounds X = 10^(k/4), 4 <= k <= 24, and the curves 11a3, 37a, 389a and 5077a of ranks 0, 1, 2 and 3.
A dashed line of slope r runs through the last point of the curve of rank r.

The method: the values of P_E(X) come from the function Partial of examples/T4/lseries (Algorithm 12.2, with
a_p from Algorithm 12.1), rounded to four places. The bounds are rounded to integers. The script checks the
values at X = 10^3, ..., 10^6 against the table of Section 12.1 and the slopes of the least squares lines
through the last 13 points (from 10^3 to 10^6), which are near the ranks.
"""

import math

from mhb.figlib import FULL, figure

X = [10, 18, 32, 56, 100, 178, 316, 562, 1000, 1778, 3162, 5623, 10000, 17783, 31623, 56234, 100000, 177828,
     316228, 562341, 1000000]
P = {
    0: [5.9524, 5.3868, 5.1418, 6.6452, 6.4878, 7.0922, 5.7828, 6.3718, 5.7345, 6.2667, 6.0702, 5.3978, 6.2358,
        6.0768, 6.2743, 6.1288, 6.1197, 6.1893, 6.3029, 6.2871, 6.2661],
    1: [12.0000, 24.1678, 23.3864, 34.4594, 30.5726, 39.6114, 46.0516, 45.9101, 45.6847, 56.5263, 66.5403,
        62.8052, 74.7460, 79.1121, 90.4285, 79.4970, 92.3195, 98.7331, 99.0006, 100.3348, 107.0462],
    2: [16.7143, 44.8831, 48.3673, 59.1515, 151.4326, 137.5893, 165.3527, 190.0730, 328.6310, 414.3926,
        378.0861, 432.1239, 637.8856, 526.8232, 602.6697, 681.3834, 827.9656, 923.8415, 902.4717, 1088.4006,
        1148.6563],
    3: [20.0000, 58.6425, 147.9919, 271.4325, 435.7424, 400.2436, 764.6077, 1109.7183, 1829.6426, 1668.6463,
        2128.3498, 2998.9806, 3096.4863, 5971.9036, 5638.6679, 6050.7392, 6800.6863, 8021.2519, 10189.9387,
        10756.6911, 11603.2080],
}
NAMES = {0: "11a3", 1: "37a", 2: "389a", 3: "5077a"}

assert len(X) == 21 and all(abs(x - 10 ** (k / 4)) < 0.5 for k, x in zip(range(4, 25), X))
assert all(len(v) == 21 for v in P.values())
TABLE = {0: (5.73, 6.24, 6.12, 6.27), 1: (45.68, 74.75, 92.32, 107.05), 2: (328.6, 637.9, 828.0, 1148.7),
         3: (1829.6, 3096.5, 6800.7, 11603.2)}
for r, row in TABLE.items():
    for i, want in zip((8, 12, 16, 20), row):
        assert abs(P[r][i] - want) < 0.06, (r, i)
# For 37a the first factor is 5/2 at p = 2, and with 7/3 at p = 3, 8/5 at p = 5 and 9/7 at p = 7 the product
# up to 10 is 12.
assert abs(5 / 2 * 7 / 3 * 8 / 5 * 9 / 7 - P[1][0]) < 1e-9

U = [math.log(math.log(x)) for x in X]
L = {r: [math.log(v) for v in P[r]] for r in P}


def slope(xs, ys):
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    return sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / sum((a - mx) ** 2 for a in xs)


SLOPES = [slope(U[8:], L[r][8:]) for r in range(4)]
assert all(abs(s - r) < 0.35 for r, s in enumerate(SLOPES)), SLOPES
assert max(L[3]) < 9.5 and min(L[0]) > 1.6

ALT = ("Four broken lines of dots against log log X from about 0.8 to 2.6. The lowest, for the curve of rank 0, "
       "stays level near log P = 1.8. The others climb, more steeply for higher rank, to about 4.7, 7.0 and 9.4 "
       "for ranks 1, 2 and 3. Dashed lines of slopes 0, 1, 2 and 3 pass through the last point of each.")


@figure("t4-bsdm-opening", size=(FULL, 3.0), aspect="auto", alt=ALT)
def opening(c):
    c.view(0.55, 3.25, -0.6, 10.4)
    c.axes(0.7, 2.75, 0, 9.6, xlabel=r"\log\log X", ylabel=r"\log P_E(X)", xticks=(1.0, 1.5, 2.0, 2.5),
           yticks=(2, 4, 6, 8), origin=(0.7, 0), zero="", over=0.12)
    for r in range(4):
        col = f"series{r + 1}"
        pts = list(zip(U, L[r]))
        c.path(pts, color=col, width=0.7)
        for p in pts:
            c.point(p, color=col, r=1.1)
        u1, v1 = pts[-1]
        u0 = 1.0 if r < 3 else 1.7
        c.path([(u0, v1 - r * (u1 - u0)), (u1, v1)], color="muted", width=0.5, dash="dashed")
        c.text((u1, v1), f"{NAMES[r]}, rank {r}", pos="right", color=col, size="footnotesize")
