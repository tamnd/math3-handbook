"""N9, Chapter 7, fig:psv-weyl. The number of eigenvalues up to lambda and the first term of Weyl's law.

For the square of side pi the eigenvalues are m^2 + n^2, for the unit disc j_{m,k}^2, twice for m >= 1. The program
asserts the counts 69 and 756 for the square and 21 and 232 for the disc at lambda = 100 and 1000.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

S = 2 * np.pi * np.arange(128) / 128
X = np.linspace(0.25, 32, 1271)


def bessel(m, x):
    """The mean of cos(m s - x sin s) over a period. With 128 points it is exact to rounding for x <= 32, m <= 32."""
    return np.cos(m * S - np.multiply.outer(np.asarray(x, float), np.sin(S))).mean(axis=-1)


def zeros(m):
    v = bessel(m, X)
    out = []
    for i in range(len(X) - 1):
        if X[i] > max(m, 1) and v[i] * v[i + 1] < 0:
            a, b = X[i], X[i + 1]
            for _ in range(40):
                c = (a + b) / 2
                a, b = (c, b) if bessel(m, c) * v[i] > 0 else (a, c)
            out.append((a + b) / 2)
    return out


SQUARE = sorted(m * m + n * n for m in range(1, 33) for n in range(1, 33))
DISC = sorted(z * z for m in range(32) for z in zeros(m) for _ in range(1 if m == 0 else 2))


def count(vals, x):
    return sum(v <= x for v in vals)


assert (count(SQUARE, 100), count(SQUARE, 1000)) == (69, 756)
assert (count(DISC, 100), count(DISC, 1000)) == (21, 232)


def steps(vals, end):
    pts, n = [(0, 0)], 0
    for v in vals:
        if v > end:
            break
        pts += [(v, n), (v, n + 1)]
        n += 1
    return pts + [(end, n)]


END = 200
ALT = ("Two panels with lambda from 0 to 200. In each a curve of small steps rises. The straight line of the first term "
       "lies above it. The dashed curve, with the boundary term taken off, goes through the middle of the steps. (a) The "
       "steps reach 144 and the line 157. (b) The steps reach 42 and the line 50.")
assert 140 <= count(SQUARE, END) <= 148 and 41 <= count(DISC, END) <= 45


@figure("n9-psv-weyl", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def draw(a, b):
    for c, vals, slope, edge, top, ticks in ((a, SQUARE, math.pi / 4, 1.0, 160, [50, 100, 150]),
                                             (b, DISC, 0.25, 0.5, 51, [10, 20, 30, 40, 50])):
        c.axes(0, END, 0, top, xlabel=r"\lambda", ylabel="N", xticks=[100, 200], yticks=ticks, over=top / 25)
        c.path(steps(vals, END), color="series1", width=0.9)
        c.path([(0, 0), (END, slope * END)], color="series2", width=0.9)
        start = (edge / slope) ** 2
        c.function(lambda x, s=slope, e=edge: s * x - e * math.sqrt(x), start, END, n=120, color="series3", dash="dashed",
                   width=0.9)
