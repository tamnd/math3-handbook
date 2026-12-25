"""N23, Chapter 2, fig:eums-terms. The sizes of the terms |B_{2j}| / (2j (2j-1) x^(2j-1)) of the Stirling series.

The points are for x = 1, 3, 10 and j <= 40, on a logarithmic scale, as far as the terms are below 10^4. The program
computes the Bernoulli numbers as fractions and checks the place and the size of the least term for each x: j = 4, 10,
32 and 5.95e-4, 1.198e-9, 5.193e-29.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

J = 40


def bernoulli(n):
    b = [Fraction(1)]
    for m in range(1, n + 1):
        b.append(-sum(math.comb(m + 1, k) * b[k] for k in range(m)) / (m + 1))
    return b


B = bernoulli(2 * J)


def term(x, j):
    return float(abs(B[2 * j]) / (2 * j * (2 * j - 1) * x ** (2 * j - 1)))


LEAST = {1: (4, 5.952e-4), 3: (10, 1.198e-9), 10: (32, 5.193e-29)}
for _x, (_j, _v) in LEAST.items():
    assert min(range(1, J + 1), key=lambda j: term(_x, j)) == _j and abs(term(_x, _j) / _v - 1) < 1e-3

ALT = ("Three rows of dots show the logarithm of the size of the terms for j from 1 to 40. For x = 1 the terms are "
       "least at j = 4, near -3, and then grow quickly. For x = 3 they fall to about -9 at j = 10 and grow again. For "
       "x = 10 they fall to about -28 at j = 32, and after this they begin to grow slowly. A circle marks each "
       "least term.")


@figure("n23-eums-terms", size=(FULL * 0.82, 2.7), aspect="auto", alt=ALT)
def terms(c):
    c.axes(0, 42, -30, 4.5, xlabel="j", ylabel=r"\log_{10}", xticks=[4, 10, 20, 32, 40],
           yticks=[-28, -21, -14, -7, 0], over=1.2, zero="", origin=(0, -30))
    for x, col, at, pos in ((1, "series1", 12, "left"), (3, "series2", 25, "above left"),
                            (10, "series3", 22, "above right")):
        pts = [(j, math.log10(term(x, j))) for j in range(1, J + 1) if term(x, j) < 1e4]
        c.polyline(pts, color=col, width=0.5)
        c.points(pts, color=col, r=1.1)
        j = LEAST[x][0]
        c.point((j, math.log10(term(x, j))), color=col, hollow=True, r=2.8)
        c.label((at, math.log10(term(x, at))), f"x = {x}", pos=pos, size="scriptsize", color=col, gap=4)
