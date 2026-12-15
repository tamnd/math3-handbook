"""S21, Chapter 12, fig:bdi-shapes (03-bdi-shape.md).

Bin(10, p) for p = 0.2, 0.5, 0.8. The chart for 0.5 is symmetric; the charts for 0.2 and 0.8 are mirror images,
since P(X = k) for p equals P(X = 10 - k) for 1 - p. The most likely values are 2, 5 and 8 (floor of 11p).
"""
from math import comb, floor, isclose

from mhb.figlib import FULL, figure, tint

N = 10
PS = (0.2, 0.5, 0.8)


def dist(p):
    return [comb(N, k) * p**k * (1 - p) ** (N - k) for k in range(N + 1)]


D = {p: dist(p) for p in PS}
assert all(isclose(D[0.2][k], D[0.8][N - k]) for k in range(N + 1))
assert [max(range(N + 1), key=D[p].__getitem__) for p in PS] == [floor((N + 1) * p) for p in PS] == [2, 5, 8]
S = 6  # one unit of probability is S units of height


@figure("s21-bdi-shapes", size=(FULL, 1.9), panels=3, aspect="auto", alt="Three bar charts of Bin(10, p), with k from 0 to 10. For p = 0.2 the tallest bar is at 2 and a long tail of short bars goes to the right. For p = 0.5 the chart is symmetric about 5. For p = 0.8 the chart is the mirror image of the first, with the tallest bar at 8.")
def shapes(a, b, c):
    for cv, p in zip((a, b, c), PS):
        cv.axes(-0.8, 10.8, 0, 2, xlabel="", ylabel="", xticks=[0, 5, 10], yticks=[], origin=(-0.8, 0), zero="")
        for k, q in enumerate(D[p]):
            cv.polygon([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, S * q), (k - 0.35, S * q)],
                       fill=tint("accent", 0.6), color="accent")
        cv.text((5, 2.25), f"$p = {p:g}$", pos="center", size="small")
