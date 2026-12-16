"""P2, Chapter 3, fig:pest-serial-numbers (02-pest-estimators.md). Two unbiased estimators of N from 5 serial numbers.

Five serial numbers are drawn without replacement from 1, ..., N with N = 100. The program computes the exact laws of
the two estimators of sec:pest-estimators: (6/5) M - 1 with M the largest number, from P(M = m) = C(m-1, 4)/C(100, 5),
and 2 Xbar - 1, from the number of 5-subsets of {1, ..., 100} with each sum (a table built one element at a time). It
draws both laws as histograms with bins of width 10 on the scale of the estimate. It checks that both laws have the
mean 100 and the variances (N - n)(N + 1)/(n (n + 2)) = 274.1 and (N - n)(N + 1)/(3 n) = 639.7.
"""

import math

from mhb.figlib import FULL, figure, style

N, n = 100, 5
TOTAL = math.comb(N, n)
LAW_MAX = {1.2 * m - 1: math.comb(m - 1, n - 1) / TOTAL for m in range(n, N + 1)}
# count[k][s]: the number of k-subsets with the sum s
SMAX = sum(range(N - n + 1, N + 1))
count = [[0] * (SMAX + 1) for _ in range(n + 1)]
count[0][0] = 1
for v in range(1, N + 1):
    for k in range(n, 0, -1):
        row, prev = count[k], count[k - 1]
        for s in range(SMAX, v - 1, -1):
            row[s] += prev[s - v]
assert sum(count[n]) == TOTAL
LAW_MEAN = {2 * s / n - 1: c / TOTAL for s, c in enumerate(count[n]) if c}


def moments(law):
    m = sum(x * p for x, p in law.items())
    return m, sum((x - m) ** 2 * p for x, p in law.items())


for law, v in ((LAW_MAX, (N - n) * (N + 1) / (n * (n + 2))), (LAW_MEAN, (N - n) * (N + 1) / (3 * n))):
    m, var = moments(law)
    assert abs(m - N) < 1e-9 and abs(var - v) < 1e-6
assert abs(moments(LAW_MAX)[1] - 274.14) < 0.01 and abs(moments(LAW_MEAN)[1] - 639.67) < 0.01

W = 10


def hist(law):
    h = {}
    for x, p in law.items():
        b = math.floor(x / W)
        h[b] = h.get(b, 0) + p / W
    return h


HM, HA = hist(LAW_MAX), hist(LAW_MEAN)
assert abs(sum(HM.values()) * W - 1) < 1e-12 and abs(sum(HA.values()) * W - 1) < 1e-12
TOP = max(max(HM.values()), max(HA.values()))
assert 0.03 < TOP < 0.035

ALT = ("Two histograms on one axis from 0 to 200, the estimate of N. The histogram of the estimator from the maximum "
       "is tall and narrow, with a sharp right edge at 119 and a long left tail. The histogram of twice the mean minus "
       "one is low, wide and nearly symmetric about 100. A vertical dashed line marks N = 100.")


def steps(h):
    pts = []
    for b in range(min(h), max(h) + 1):
        y = 1000 * h.get(b, 0)
        pts += [(b * W, y), ((b + 1) * W, y)]
    return [(pts[0][0], 0)] + pts + [(pts[-1][0], 0)]


@figure("p2-pest-serial-numbers", size=(FULL, 2.1), aspect="auto", alt=ALT)
def serial(a):
    a.axes(0, 200, 0, 35, xlabel=r"\text{estimate}", ylabel=r"\text{density}\times 1000",
           xticks=[50, 100, 150, 200], yticks=[10, 20, 30], over=8, zero="0")
    a.region(steps(HA), color="muted", k=0.75, edge="muted")
    a.region(steps(HM), color="accent", k=0.6, edge="accent")
    a.segment((100, 0), (100, 36), color="ink", width=style.CTRL, dash="dashed")
    a.label((100, 36), r"N = 100", pos="above", size="scriptsize")
    a.label((126, 1000 * HM[11]), r"\tfrac{6}{5}M - 1", pos="right", color="accent", size="scriptsize")
    a.label((160, 1000 * HA[15]), r"2\overline{X} - 1", pos="above right", color="muted", size="scriptsize")
