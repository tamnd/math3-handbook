"""C23, Chapter 3, fig:popm-beetle. The shares of the three age classes of the beetle of eq:popm-beetle, from
equal numbers at t = 0, for the matrix L (the shares repeat every three years) and for the changed matrix with
f_2 = 1 of eq:popm-beetle-two (the shares tend to the stable distribution w).

The program checks L^3 = I, the total 3.677 and the shares (0.6161, 0.3144, 0.0694) at t = 12 from one newborn
(ex:popm-beetle-forget), and w = (0.6444, 0.2765, 0.0791) of
ex:popm-beetle-forget.
"""

from mhb.figlib import FULL, figure

L = ((0, 0, 6), (0.5, 0, 0), (0, 1 / 3, 0))
LT = ((0, 1, 6), (0.5, 0, 0), (0, 1 / 3, 0))


def mul(a, n):
    return tuple(sum(a[i][j] * n[j] for j in range(3)) for i in range(3))


def shares(a, steps):
    n, out = (60.0, 60.0, 60.0), []
    for _ in range(steps + 1):
        s = sum(n)
        out.append(tuple(x / s for x in n))
        n = mul(a, n)
    return out


for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
    assert max(abs(x - y) for x, y in zip(mul(L, mul(L, mul(L, e))), e)) < 1e-12
SA, SB = shares(L, 12), shares(LT, 30)
ONE = (1.0, 0.0, 0.0)
for _ in range(12):
    ONE = mul(LT, ONE)
assert abs(sum(ONE) - 3.677) < 5e-4
assert max(abs(x / sum(ONE) - y) for x, y in zip(ONE, (0.6161, 0.3144, 0.0694))) < 5e-5
# w from the power method, to more digits
n = (1.0, 1.0, 1.0)
for _ in range(400):
    n = mul(LT, n)
    s = sum(n)
    n = tuple(x / s for x in n)
W = n
assert max(abs(x - y) for x, y in zip(W, (0.6444, 0.2765, 0.0791))) < 5e-5
assert abs(SA[3][0] - 1 / 3) < 1e-12 and abs(SA[1][0] - 360 / 410) < 1e-12

ALT = ("Two panels, time t across and the share of each class up, from 0 to 1. Three broken lines, one for each age "
       "class, start at 1/3. On the left, for the matrix L, the lines repeat the same pattern every three years: "
       "class 1 jumps to 0.88, then 0.39, then back to 1/3. On the right, for the changed matrix, the lines swing "
       "less and less and settle at the dashed levels 0.64, 0.28 and 0.08 of the stable distribution.")
COLS = ("series1", "series2", "series3")


@figure("c23-popm-beetle", size=(FULL, 2.2), panels=2, aspect="auto", alt=ALT)
def beetle(left, right):
    for c, data, tmax, ticks in ((left, SA, 12, [3, 6, 9, 12]), (right, SB, 30, [10, 20, 30])):
        c.axes(0, tmax + 0.5, 0, 1.25, xlabel="t", ylabel="\\text{share}", xticks=ticks, yticks=[0.5, 1], over=0.1)
        for i, col in enumerate(COLS):
            c.polyline([(t, s[i]) for t, s in enumerate(data)], color=col)
            for t, s in enumerate(data):
                c.point((t, s[i]), r=1.1, color=col)
        for i, col in enumerate(COLS):
            c.label((tmax * (0.08 + 0.3 * i), 1.15), "\\text{class } %d" % (i + 1), pos="right",
                    size="footnotesize", color=col)
    for i, col in enumerate(COLS):
        right.segment((0, W[i]), (30.5, W[i]), color=col, dash="dashed", width=0.5)
