"""S21, Chapter 12, fig:bdi-grow (04-bdi-mean.md).

The proportion X/n of heads in n tosses of a fair coin for n = 10, 40, 160. The bar at k/n has the height
n P(X = k), so each chart has the area 1. The standard deviation of X/n is 1/(2 sqrt n): 0.158, 0.079, 0.040.
"""
from math import comb, isclose, sqrt

from mhb.figlib import FULL, figure, tint

NS = (10, 40, 160)


def heights(n):
    return [n * comb(n, k) / 2**n for k in range(n + 1)]


for n in NS:
    h = heights(n)
    assert isclose(sum(x / n for x in h), 1)
    assert isclose(sqrt(sum((k / n - 0.5) ** 2 * comb(n, k) / 2**n for k in range(n + 1))), 1 / (2 * sqrt(n)))
YMAX = max(heights(160))
assert 10 < YMAX < 10.2


@figure("s21-bdi-grow", size=(FULL, 1.9), panels=3, aspect="auto", alt="Three bar charts of the proportion of heads, from 0 to 1, for 10, 40 and 160 tosses of a fair coin. For 10 tosses the bars are wide and spread over the whole axis. For 40 tosses they are narrower, and for 160 tosses they form a narrow bell about one half.")
def grow(a, b, c):
    for cv, n in zip((a, b, c), NS):
        cv.axes(-0.05, 1.05, 0, 11, xlabel="", ylabel="", xticks=[0, 0.5, 1], yticks=[], origin=(-0.05, 0),
                zero="")
        w = 0.36 / n
        for k, h in enumerate(heights(n)):
            x = k / n
            cv.polygon([(x - w, 0), (x + w, 0), (x + w, h), (x - w, h)], fill=tint("accent", 0.45), color=None)
        cv.text((0.5, 12.2), f"$n = {n}$", pos="center", size="small")
