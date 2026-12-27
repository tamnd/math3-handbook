"""N24, Chapter 4, fig:abeq-noise. The column of gas from 80 lines, with exact data and with errors of 1 percent.

f(r) = (1 - r^2)^2 (1 + 4 r^2). The rings are found from the outside to the center, as in the program Rings of
examples/N24/abel. The errors are the numbers z -> 48271 z mod 2^31 - 1 with the start 1, scaled to at most 1 percent of
F(0). The program checks the root of the mean square error and the largest error of the text.
"""

import math

from mhb.figlib import FULL, figure

N = 80


def f(r):
    return (1 - r * r) ** 2 * (1 + 4 * r * r)


def F(p):
    w = 1 - p * p
    return 16 / 3 * w ** 2.5 - 128 / 35 * w ** 3.5


def rings(data):
    n = len(data)

    def chord(i, j):
        return 2 / n * math.sqrt(j * j - i * i)

    out = [0.0] * n
    for i in range(n - 1, -1, -1):
        rest = data[i] - sum(out[j] * (chord(i, j + 1) - chord(i, j)) for j in range(i + 1, n))
        out[i] = rest / chord(i, i + 1)
    return out


EXACT = [F(i / N) for i in range(N)]
NOISY, _z = [], 1
for _v in EXACT:
    _z = _z * 48271 % 2147483647
    NOISY.append(_v + 0.01 * F(0) * (2 * _z / 2147483647 - 1))
MIDDLE = [(j + 0.5) / N for j in range(N)]
GOOD, BAD = rings(EXACT), rings(NOISY)
for _r, _rms, _big in ((GOOD, 0.00122, None), (BAD, 0.09087, 0.43173)):
    _e = [abs(x - f(r)) for x, r in zip(_r, MIDDLE)]
    assert abs(math.sqrt(sum(x * x for x in _e) / N) - _rms) < 1e-5
    assert _big is None or abs(max(_e) - _big) < 1e-5

ALT = ("Two pictures of the same curve f, which starts at 1, rises to 1.16 and falls to 0 at r = 1. In the left one "
       "80 dots lie on the curve. In the right one the dots are scattered around the curve, most of all near r = 0, "
       "where some are far from it.")


@figure("n24-abeq-noise", size=(FULL * 0.9, 2.0), panels=2, aspect="auto", alt=ALT)
def noise(a, b):
    for c, dots in ((a, GOOD), (b, BAD)):
        c.axes(0, 1.05, 0, 1.5, xlabel="r", ylabel="", xticks=[0.5, 1], xticklabels=["0.5", "1"], yticks=[1],
               over=0.04)
        c.function(f, 0, 1, n=160, color="series1", width=1.0)
        c.points(list(zip(MIDDLE, dots)), color="series2", r=1.1)
