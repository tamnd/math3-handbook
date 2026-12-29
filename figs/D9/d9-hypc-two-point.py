"""D9, Chapter 6, fig:hypc-two-point. The ratio R(eps) = ||1 + rho eps x||_4 / ||1 + eps x||_2 for a uniform sign x,
for rho = 0.5, 1/sqrt(3) and 0.7, over 0 <= eps <= 4.

The program checks that the curves of 0.5 and 1/sqrt(3) stay at most 1, that the curve of 0.7 is above 1 at
eps = 0.2 and below 1 at eps = 4, that R(eps) - 1 = O(eps^4) for rho = 1/sqrt(3), and that R(eps) tends to rho:
R(10^6) is within 10^-5 of rho and R(4) lies above rho for each curve.
"""

import math

from mhb.figlib import figure, style


def norm(a, b, r):
    return ((abs(a + b) ** r + abs(a - b) ** r) / 2) ** (1 / r)


def ratio(rho):
    return lambda e: norm(1, rho * e, 4) / norm(1, e, 2)


R3 = 1 / math.sqrt(3)
CURVES = [(0.5, "0.5", "series3"), (R3, r"1/\sqrt{3}", "series1"), (0.7, "0.7", "series2")]
GRID = [4 * i / 400 for i in range(401)]
for rho in (0.5, R3):
    assert all(ratio(rho)(e) <= 1 + 1e-12 for e in GRID)
assert ratio(0.7)(0.2) > 1 and ratio(0.7)(4) < 1
assert abs(ratio(R3)(0.01) - 1) < 1e-7
for rho, _, _ in CURVES:
    assert abs(ratio(rho)(1e6) - rho) < 1e-5 and ratio(rho)(4) > rho
LAB = {rho: (4, ratio(rho)(4)) for rho, _, _ in CURVES}

ALT = ("Three curves of a ratio of norms against epsilon from 0 to 4, with a dashed line at height 1. All three "
       "start at 1. The curve of rho = 0.7 rises a little above the dashed line near 0 and then falls. The curve "
       "of rho = 1 over the root of 3 starts flat at 1 and falls. The curve of rho = 0.5 falls at once. For large "
       "epsilon the curves fall toward the heights 0.7, 0.58 and 0.5.")


@figure("d9-hypc-two-point", size=(3.8, 2.5), aspect="auto", alt=ALT)
def two_point(c):
    c.axes(0, 4, 0.4, 1.1, xlabel=r"\varepsilon", ylabel=r"\lVert \cdot \rVert_4 / \lVert \cdot \rVert_2", xticks=[0, 1, 2, 3, 4],
           yticks=[0.5, 0.6, 0.7, 0.8, 0.9, 1], over=0.25, origin=(0, 0.4), zero="")
    c.segment((0, 1), (4, 1), color="muted", width=style.CTRL, dash="dashed")
    for rho, name, col in CURVES:
        c.curve([(e, ratio(rho)(e)) for e in GRID], color=col, width=style.CURVE)
        c.label(LAB[rho], r"\rho = " + name, pos="right", size="footnotesize")
