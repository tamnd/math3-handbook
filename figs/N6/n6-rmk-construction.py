"""N6, Chapter 12, fig:rmk-construction. The measure of an open set U as the supremum of Lambda f over f < U.

Here U = (0, 1) u (1.5, 3) and Lambda f = int f(x) dx. For r > 0 let f_r be the sum of the inner tents of width r of
the two intervals: each is 0 outside [a + r, b - r], 1 on [a + 2r, b - 2r] and linear between. The support of f_r is
a compact subset of U, and Lambda f_r = (1 - 3r) + (1.5 - 3r) = 2.5 - 6r. The figure shades U and draws f_r for r =
0.1, 0.05 and 0.02, with Lambda f_r = 1.9, 2.2 and 2.38. These values increase to mu(U) = 2.5.

The program checks Lambda f_r = 2.5 - 6r by the midpoint rule with cells of width 0.001 (to 1e-9), and that each f_r
is 0 outside U.
"""

import numpy as np

from mhb.figlib import FULL, figure

U = [(0.0, 1.0), (1.5, 3.0)]
RS = [0.1, 0.05, 0.02]


def f(r, x):
    return sum(np.clip(np.minimum((x - a) / r - 1, (b - x) / r - 1), 0, 1) for a, b in U)


XM = (np.arange(3400) + 0.5) / 1000 - 0.2
for r in RS:
    assert abs(f(r, XM).sum() / 1000 - (2.5 - 6 * r)) < 1e-9
    out = ~(((XM > 0) & (XM < 1)) | ((XM > 1.5) & (XM < 3)))
    assert np.all(f(r, XM)[out] == 0)

ALT = ("An open set U made of two intervals is shaded. Three trapezoid functions, each zero near the ends of the "
       "intervals and one in the middle, fill more and more of the two intervals. Labels in the colour of each "
       "function give its value of r.")


@figure("n6-rmk-construction", size=(FULL, 1.5), aspect="auto", alt=ALT)
def construction(a):
    a.axes(-0.3, 3.3, 0, 1.15, xlabel="x", ylabel="", xticks=[1, 1.5, 3], xticklabels=["1", r"\tfrac32", "3"],
           yticks=[1], over=0.12)
    for lo, hi in U:
        a.region([(lo, 0), (hi, 0), (hi, 1.15), (lo, 1.15)], color="series1", k=0.88)
    a.label((0.5, 1.15), "U", pos="above", size="footnotesize")
    a.label((2.25, 1.15), "U", pos="above", size="footnotesize")
    xs = np.linspace(-0.3, 3.3, 3601)
    for i, r in enumerate(RS):
        a.path(list(zip(xs, f(r, xs))), color=f"series{i + 1}", width=0.9)
        a.label((1.25, 0.85 - 0.25 * i), f"r = {r:g}", pos="center", color=f"series{i + 1}", size="footnotesize")
