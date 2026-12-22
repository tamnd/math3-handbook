"""G8, Chapter 4, fig:rcur-small-balls.

The volume of a ball of radius r divided by 4 pi r^3/3, in S^3: 3 (r - sin r cos r)/(2 r^3), and in H^3:
3 (sinh r cosh r - r)/(2 r^3). (a) Both for 0 < r <= 1.2, with the parabolas 1 - r^2/5 and 1 + r^2/5. (b) The difference to the
parabola divided by r^4.

The program checks the numbers of @ex:rcur-balls: 0.951174, 0.818027, 1.051207 and 1.220145, against an integral of
4 pi sin^2 and 4 pi sinh^2 by Simpson's rule, and the limit 2/105 of the quotients.
"""

import math

import numpy as np

from g8rcurkit import Plot
from mhb.figlib import FULL, figure


def ratio(r, k):
    """The ratio for the curvature k = 1 or -1. The Taylor series avoids the cancellation for small r."""
    if r < 0.3:
        return sum(1.5 * (-k) ** j * 2 ** (2 * j + 2) / math.factorial(2 * j + 3) * r ** (2 * j) for j in range(8))
    return 1.5 * (r - math.sin(r) * math.cos(r)) / r ** 3 if k > 0 else 1.5 * (math.sinh(r) * math.cosh(r) - r) / r ** 3


def rest(r, k):
    if r < 0.3:
        return sum(1.5 * (-k) ** j * 2 ** (2 * j + 2) / math.factorial(2 * j + 3) * r ** (2 * j - 4) for j in range(2, 8))
    return (ratio(r, k) - 1 + k * r * r / 5) / r ** 4


for r, k, v in ((0.5, 1, 0.951174), (1, 1, 0.818027), (0.5, -1, 1.051207), (1, -1, 1.220145)):
    t = np.linspace(0, r, 401)
    y = np.sin(t) ** 2 if k > 0 else np.sinh(t) ** 2
    simpson = (y[0] + y[-1] + 4 * y[1::2].sum() + 2 * y[2:-1:2].sum()) * r / 1200
    assert abs(ratio(r, k) - v) < 5e-7 and abs(3 * simpson / r ** 3 - v) < 1e-6
assert abs(ratio(0.3, 1) - ratio(0.2999999, 1)) < 1e-6 and abs(rest(1e-3, 1) - 2 / 105) < 1e-7
assert abs(rest(1e-3, -1) - 2 / 105) < 1e-7
ALT = ("Two panels. On the left three curves start at 1. The curve for hyperbolic space goes up, the line for Euclidean "
       "space stays at 1 and the curve for the sphere goes down. Dashed parabolas stay close to them. On the right two "
       "curves that start at the same height 0.019 at r = 0, one goes up slowly and one goes down.")


@figure("g8-rcur-small-balls", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def balls(a, b):
    tx = [(0.5, "0.5"), (1, "1")]
    p = Plot(a, (0, 1.25), (0.65, 1.38), xlabel="r", xticks=tx, yticks=[(0.8, "0.8"), (1, "1"), (1.2, "1.2")])
    p.path([(0, 1), (1.2, 1)], color="ink", width=1.0)
    for k, c in ((-1, "accent"), (1, "series2")):
        p.f(lambda r: 1 - k * r * r / 5, 0, 1.2, color="muted", width=0.9, dash="dashed")
        p.f(lambda r: ratio(r, k), 0, 1.2, color=c, width=1.2)
    p.label((1.2, ratio(1.2, -1)), r"\mathbb{H}^3")
    p.label((1.2, 1), r"\mathbb{R}^3")
    p.label((1.2, ratio(1.2, 1)), "S^3")
    q = Plot(b, (0, 1.25), (0, 0.025), xlabel="r", xticks=tx, yticks=[(0.01, "0.01"), (0.02, "0.02")])
    q.path([(0, 2 / 105), (1.2, 2 / 105)], color="muted", width=0.7, dash="dashed")
    q.f(lambda r: rest(r, -1), 0.001, 1.2, color="accent", width=1.2)
    q.f(lambda r: rest(r, 1), 0.001, 1.2, color="series2", width=1.2)
    q.label((1.2, rest(1.2, -1)), r"\mathbb{H}^3")
    q.label((1.2, rest(1.2, 1)), "S^3")
    q.label((0.35, 2 / 105), r"\frac{2}{105}", pos="below", gap=5)
