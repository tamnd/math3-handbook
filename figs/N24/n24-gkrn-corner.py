"""N24, Chapter 11, fig:gkrn-corner. The first 16 rows and columns of T(ab) - T(a)T(b) = H(a)H(b~).

Left: a = b = 1/(1.4 - cos t) with the coefficients C r^|k|, r = 1.4 - sqrt(0.96) and C = 1/sqrt(0.96). The entry is
C^2 r^(j+k+2)/(1 - r^2). Right: a = b = sign of the imaginary part. The entry is (4/pi^2) times the sum of
1/((j+l+1)(l+k+1)) over l >= 0 with j+l and l+k even. The program checks both against sums and against the mean of a^2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

N = 16
R = 1.4 - math.sqrt(0.96)
C = 1 / math.sqrt(0.96)
_t = 2 * math.pi * np.arange(4096) / 4096
_ak = np.fft.fft(1 / (1.4 - np.cos(_t))).real / 4096
assert np.allclose(_ak[:40], C * R ** np.arange(40), atol=1e-12)
LEFT = np.array([[C * C * R ** (j + k + 2) / (1 - R * R) for k in range(N)] for j in range(N)])
_h = np.array([[_ak[j + l + 1] for l in range(60)] for j in range(N)])
assert np.allclose(LEFT, _h @ _h.T, atol=1e-12)


def tail(j, k):
    """The sum of 1/((j+l+1)(l+k+1)) over l = 0, 1, ... with l + j even; it is 0 if j - k is odd."""
    if (j - k) % 2:
        return 0.0
    if j == k:                                                 # sum of 1/n^2 over n = m, m + 2, ... with m odd
        m = j + 1 + j % 2
        return math.pi ** 2 / 8 - sum(1 / n ** 2 for n in range(1, m, 2))
    x, y = sorted((j + 1 + j % 2, k + 1 + k % 2))
    return sum(1 / n for n in range(x, y, 2)) / (y - x)        # partial fractions


RIGHT = np.array([[4 / math.pi ** 2 * tail(j, k) for k in range(N)] for j in range(N)])
_l = np.arange(400001)
for _j, _k in ((0, 0), (0, 2), (3, 7), (5, 5), (1, 2)):
    _m = (_l + _j) % 2 == 0
    _s = (1 / ((_j + _l[_m] + 1.0) * (_l[_m] + _k + 1))).sum() if (_j - _k) % 2 == 0 else 0.0
    assert abs(RIGHT[_j][_k] - 4 / math.pi ** 2 * _s) < 1e-5
assert math.isclose(RIGHT[0][0], 0.5)
LOW = -4                                                       # white from 10^-4 on


def shade(v):
    s = 0 if v <= 0 else max(0.0, 1 + math.log10(v) / -LOW)
    return tint("accent", 1 - round(0.95 * s, 2))


ALT = ("Two squares with 16 by 16 cells. Left: only the cells near the upper left corner are dark. The shade is the same along each "
       "rising diagonal and becomes lighter from one diagonal to the next, until the cells are white from about the "
       "tenth diagonal on. Right: a pattern like a chessboard with "
       "white cells where the sum of the indices is odd. The other cells are dark at the upper left and are still "
       "clearly shaded at the lower right. A bar at the right side gives the scale from 1 to 0.0001.")


@figure("n24-gkrn-corner", size=(FULL * 0.85, 2.25), panels=2, ratios=(1, 1.28), alt=ALT)
def corner(left, right):
    for c, m in ((left, LEFT), (right, RIGHT)):
        for j in range(N):
            for k in range(N):
                if m[j][k] > 10.0 ** LOW:
                    c.polygon([(k, -j), (k + 1, -j), (k + 1, -j - 1), (k, -j - 1)], fill=shade(m[j][k]), color=None)
        c.polygon([(0, 0), (N, 0), (N, -N), (0, -N)], color="ink", width=0.6)
        for i in (0, 15):
            c.label((i + 0.5, 0), str(i), pos="above", size="scriptsize", gap=2)
            c.label((0, -i - 0.5), str(i), pos="left", size="scriptsize", gap=2)
    steps = 16
    for s in range(steps):
        v = 10.0 ** (LOW * (s + 0.5) / steps)
        right.polygon([(18, -s), (19, -s), (19, -s - 1), (18, -s - 1)], fill=shade(v), color=None)
    right.polygon([(18, 0), (19, 0), (19, -N), (18, -N)], color="ink", width=0.6)
    for e, name in ((0, "1"), (-2, "10^{-2}"), (-4, "10^{-4}")):
        right.label((19, N * e / 4), name, pos="right", size="scriptsize", gap=3)
