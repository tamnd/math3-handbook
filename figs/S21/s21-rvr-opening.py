"""S21, Chapter 11, fig:rvr-opening (index.md).

Deal 30 name cards to their 30 owners in a random order. The number of pupils with their own card is k with the
probability C(30, k) D(30 - k) / 30!, where D(m) is the number of derangements of m objects (Chapter 6). The bars
for k = 0 to 6 are drawn; the mean over all k from 0 to 30 is exactly 1.
"""
from fractions import Fraction
from math import comb, e, factorial

from mhb.figlib import FULL, figure, tint

N = 30


def derangements(m):
    d = [1, 0]
    for n in range(2, m + 1):
        d.append((n - 1) * (d[-1] + d[-2]))
    return d[m]


P = [Fraction(comb(N, k) * derangements(N - k), factorial(N)) for k in range(N + 1)]
assert sum(P) == 1 and sum(k * p for k, p in enumerate(P)) == 1
assert abs(float(P[0]) - 1 / e) < 1e-9 and abs(float(P[1]) - 1 / e) < 1e-9 and 0.003 < float(P[5]) < 0.0032
S = 10  # one unit of probability is S units of height


@figure("s21-rvr-opening", size=(FULL * 0.75, 2.2), aspect="auto", alt="A bar chart with k from 0 to 6 pupils on the horizontal axis. The bars for 0 and 1 are both about 0.37 high, the bar for 2 about 0.18, the bar for 3 about 0.06, and the bars for 4, 5 and 6 are close to 0. A dashed vertical line at k = 1 marks the mean.")
def opening(c):
    c.axes(-0.6, 6.6, 0, 4, xlabel="k", ylabel="", xticks=range(7), yticks=[0, 1, 2, 3, 4],
           yticklabels=["0", "0.1", "0.2", "0.3", "0.4"], origin=(-0.6, 0), zero="")
    for k in range(7):
        h = S * float(P[k])
        c.polygon([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, h), (k - 0.3, h)], fill=tint("accent", 0.6), color="accent")
    c.segment((1, 0), (1, 4.3), color="muted", dash="dashed")
    c.text((1, 4.3), "mean 1", pos="above", size="footnotesize", color="muted")
