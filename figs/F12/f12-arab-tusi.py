"""F12, Chapter 6, fig:arab-tusi. The graph of y = 12x - x^3 for x >= 0 with the levels c = 11, 16 and 17. The kind
x^3 + c = 12x has a positive root where the graph meets the level c. The largest value is 16 at m = 2, so x^3 + 11 =
12x has two positive roots (1 and (-1 + sqrt 45)/2 = 2.854), x^3 + 16 = 12x has the one root 2, and x^3 + 17 =
12x has none. The program checks these roots and the bound 2 (b/3)^(3/2) = 16."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

b = 12.0
m = math.sqrt(b / 3)
top = b * m - m ** 3
assert m == 2.0 and top == 16.0 and math.isclose(2 * (b / 3) ** 1.5, top)


def f(t):
    return b * t - t ** 3


def root(c, lo, hi):  # f - c changes sign on [lo, hi]
    s = f(lo) - c
    for _ in range(200):
        mid = (lo + hi) / 2
        if (f(mid) - c) * s > 0:
            lo = mid
        else:
            hi = mid
    return lo


r1, r2 = root(11, 0, m), root(11, m, 3.5)
assert math.isclose(r1, 1.0, abs_tol=1e-12)
assert math.isclose(r2, (-1 + math.sqrt(45)) / 2, abs_tol=1e-12) and abs(r2 - 2.8541019662) < 1e-10
assert all(f(k / 1000) <= 16 for k in range(3501))
assert all(abs(t ** 3 - 12 * t + 16 - (t - 2) ** 2 * (t + 4)) < 1e-9 for t in (0.0, 1.0, 2.5, 3.0))
X1 = 3.6

ALT = ("The graph of y = 12x - x^3 for x from 0 to 3.6. It rises from 0 to its top value 16 at x = 2 and then falls "
       "below 0. Three horizontal lines are drawn at the heights 11, 16 and 17. The line at 11 meets the graph twice, "
       "at x = 1 and near x = 2.85. The line at 16 touches it once at x = 2. The line at 17 misses it.")


@figure("f12-arab-tusi", size=(3.4, 2.6), aspect="auto", alt=ALT)
def draw(cv):
    cv.axes(0, X1, -2, 18, xlabel="x", ylabel="y", xticks=[1, 2, 3], yticks=[5, 10, 15])
    cv.curve([(t, f(t)) for t in [k * 3.62 / 200 for k in range(201)] if f(t) >= -2.5], color="series1",
             width=style.CURVE)
    for c, col, dash in ((11, "series2", "solid"), (16, "ink", "dashed"), (17, "muted", "dotted")):
        cv.segment((0, c), (X1, c), color=col, width=style.VECTOR, dash=dash)
        cv.label((X1, c), f"c={c}", pos="right", size="footnotesize")
    cv.point((r1, 11))
    cv.point((r2, 11))
    cv.point((m, 16), "m", pos="below")
