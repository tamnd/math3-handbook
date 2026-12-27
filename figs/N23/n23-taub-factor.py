"""N23, Chapter 4, fig:taub-factor. The absolute value of the transform of K for |xi| <= 20 on a logarithmic scale.

K^(xi) = (2 - e^(-z) - e^(-sqrt2 z)) zeta(1 + z)/(1 + z) with z = 2 pi i xi. The formula of Euler and Maclaurin gives the
values of zeta. The program checks the value 1 + sqrt 2 near 0, seven values from the Go program, and the three
deepest minima: 4.99579e-5 at 12.0122, 8.98799e-5 at 16.9827 and 7.1686e-4 at 4.97048. The grid has the step 0.02, and
a smaller step near the points where the first factor is small. A search in thirds finds each minimum.
"""

import cmath
import math

from mhb.figlib import FULL, figure

B2 = (1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6, -3617 / 510)
R2 = math.sqrt(2)


def zeta(s, n=60):
    v = sum(k ** -s for k in range(1, n)) + n ** (1 - s) / (s - 1) + n ** -s / 2
    t = s * n ** (-s - 1) / 2
    for j, b in enumerate(B2, 1):
        v += b * t
        t *= (s + 2 * j - 1) * (s + 2 * j) / (n * n * (2 * j + 1) * (2 * j + 2))
    return v


def first(x):
    z = 2j * math.pi * x
    return abs(2 - cmath.exp(-z) - cmath.exp(-R2 * z))


def size(x):
    if x == 0:
        return 1 + R2
    z = 2j * math.pi * x
    return first(x) * abs(zeta(1 + z) / (1 + z))


GO = {0.25: 1.337323, 0.5: 0.660966, 1: 0.290221, 2: 0.0739503, 5: 0.00986299, 10: 0.0345145, 20: 0.0292059}
assert abs(size(1e-6) - 1 - R2) < 1e-4 and all(abs(size(x) / v - 1) < 1e-5 for x, v in GO.items())

XS = []
_x = 0.0
while _x < 20:
    XS.append(_x)
    _x += 0.002 if first(_x) < 0.12 else 0.006 if first(_x) < 0.5 else 0.02
XS.append(20.0)
YS = [size(x) for x in XS]
DIPS = []
for _i in range(1, len(XS) - 1):
    if YS[_i - 1] > YS[_i] < YS[_i + 1]:
        _a, _b = XS[_i - 1], XS[_i + 1]
        while _b - _a > 1e-9:
            _c, _d = _a + (_b - _a) / 3, _b - (_b - _a) / 3
            _a, _b = (_a, _d) if size(_c) < size(_d) else (_c, _b)
        DIPS.append((size(_a), _a))
LOW = sorted(DIPS)
for (_v, _x), (_w, _u) in zip(LOW, ((4.99579e-5, 12.0122), (8.98799e-5, 16.9827), (7.1686e-4, 4.97048))):
    assert abs(_v / _w - 1) < 1e-4 and abs(_x - _u) < 1e-4
XS = sorted(XS + [x for _, x in DIPS])
YS = [size(x) for x in XS]

ALT = ("A symmetric graph on a logarithmic scale for xi from -20 to 20. It has its greatest value, about 2.4, at 0. On "
       "each side it has many narrow dips. The deepest one is near 12.01 and goes down to 0.00005. The next one is near "
       "16.98 and goes down to 0.00009. Between the dips the graph stays between about 0.01 and 1.")


@figure("n23-taub-factor", size=(FULL * 0.85, 2.8), aspect="auto", alt=ALT)
def factor(c):
    c.axes(-20.5, 20.5, -5, 0.6, xlabel=r"\xi", ylabel=r"|\hat K|", xticks=[-20, -10, 0, 10, 20],
           xticklabels=["-20", "-10", "0", "10", "20"], yticks=[-4, -3, -2, -1, 0],
           yticklabels=["10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}", "1"], over=0.7, zero="", origin=(-20.5, -5))
    right = [(x, math.log10(y)) for x, y in zip(XS, YS)]
    c.polyline([(-x, y) for x, y in reversed(right[1:])] + right, color="series1", width=0.7)
    low = (LOW[0][1], math.log10(LOW[0][0]))
    c.label(low, r"5.0 \cdot 10^{-5}", pos="below", size="scriptsize", color="series1", gap=3)
    c.label((-low[0], low[1]), r"5.0 \cdot 10^{-5}", pos="below", size="scriptsize", color="series1", gap=3)
