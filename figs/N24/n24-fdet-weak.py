"""N24, Chapter 2, fig:fdet-weak. The kernel |x - y|^(-1/2) on [0, 1] and the kernel l of the square of its operator.

The program checks the formula l(x, y) = pi + 2 arsinh sqrt(x/(y - x)) + 2 arsinh sqrt((1 - y)/(y - x)) for x < y
against the integral of |x - z|^(-1/2) |z - y|^(-1/2) over z in [0, 1]. The integral is split at x and y and each
part is taken with a substitution that removes the root at the end.
"""

import math

from mhb.figlib import FULL, figure

X = 0.4
TOP = 11.0


def k(y):
    return abs(X - y) ** -0.5


def l(y):
    a, b = min(X, y), max(X, y)
    return math.pi + 2 * math.asinh(math.sqrt(a / (b - a))) + 2 * math.asinh(math.sqrt((1 - b) / (b - a)))


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def integral(y):
    a, b = min(X, y), max(X, y)
    left = simpson(lambda s: 2 / math.sqrt(s * s + b - a), 0, math.sqrt(a))
    right = simpson(lambda s: 2 / math.sqrt(s * s + b - a), 0, math.sqrt(1 - b))
    middle = simpson(lambda t: 2.0, 0, math.pi / 2)    # z = a + (b - a) sin^2 t
    return left + middle + right


for _y in (0.05, 0.3, 0.45, 0.7, 0.95):
    assert abs(integral(_y) - l(_y)) < 1e-9
for _e in (1e-6, 1e-8):
    assert abs(l(X + _e) - l(X + _e / 100) + 2 * math.log(100)) < 1e-2
GAP_K = TOP ** -2.0
GAP_L = 0.1
while l(X + GAP_L) < TOP:
    GAP_L *= 0.98

ALT = ("Two curves over y from 0 to 1, both without a bound at y = 0.4, where a thin vertical line stands. The "
       "dashed curve is near 1.6 at y = 0 and near 1.3 at y = 1 and rises only close to 0.4. The solid curve is near "
       "5.2 at y = 0 and near 4.6 at y = 1, lies above the dashed one over most of the interval, and rises more "
       "slowly near 0.4.")
assert abs(l(0) - 5.2) < 0.01 and abs(l(1) - 4.64) < 0.01
assert abs(k(0) - 1.58) < 0.01 and abs(k(1) - 1.29) < 0.01


@figure("n24-fdet-weak", size=(FULL * 0.8, 2.6), aspect="auto", alt=ALT)
def weak(c):
    c.axes(0, 1, 0, TOP, xlabel="y", ylabel="", xticks=[0, 0.4, 1], yticks=[2, 4, 6, 8, 10],
           xticklabels=["0", "x = 0.4", "1"], over=0.03, zero="")
    c.segment((X, 0), (X, TOP), color="muted", width=0.5)
    for f, g, col, dash in ((k, GAP_K, "series2", "dashed"), (l, GAP_L, "series1", "solid")):
        for s, end in ((-1, X), (1, 1 - X)):
            near = [g * (end / 2 / g) ** (i / 100) for i in range(100)]
            far = [end * (1 - (1 - i / 100) ** 3 / 2) for i in range(101)]
            c.curve([(X + s * v, f(min(1, max(0, X + s * v)))) for v in near + far], color=col, width=1.2, dash=dash)
    c.label((0.75, l(0.75)), "l(x, y)", pos="above right", size="footnotesize", color="series1", gap=3)
    c.label((0.75, k(0.75)), r"|x - y|^{-1/2}", pos="below", size="footnotesize", color="series2", gap=5)
