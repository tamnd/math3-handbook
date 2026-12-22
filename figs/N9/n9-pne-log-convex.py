"""N9, Chapter 8, fig:pne-log-convex. The logarithm of the norm of three solutions of the heat equation on (0, 1).

The starts have the norm 1: the first mode, the third mode, and sqrt(2) (0.1 sin(pi x) + sqrt(0.99) sin(3 pi x)). The
program checks the norm of the mixture with a sum over 300 points and checks that its logarithm is convex.
"""

import math

from mhb.figlib import WIDE, figure

L1, L3 = math.pi ** 2, 9 * math.pi ** 2


def mixture(t):
    return 0.5 * math.log(0.01 * math.exp(-2 * L1 * t) + 0.99 * math.exp(-2 * L3 * t))


def norm_sum(t, m=300):
    r2 = math.sqrt(2)
    return math.sqrt(sum((r2 * (0.1 * math.exp(-L1 * t) * math.sin(math.pi * j / m) + math.sqrt(0.99)
                                * math.exp(-L3 * t) * math.sin(3 * math.pi * j / m))) ** 2 for j in range(m)) / m)


T = 0.08
for j in range(5):
    assert abs(math.log(norm_sum(j * T / 4)) - mixture(j * T / 4)) < 1e-10
grid = [mixture(j * T / 200) for j in range(201)]
assert abs(grid[0]) < 1e-12 and all(a + c > 2 * b for a, b, c in zip(grid, grid[1:], grid[2:]))

ALT = ("Three graphs that start at (0, 0). A line with the slope minus pi squared, a much steeper line with the slope "
       "minus 9 pi squared, and a convex curve between them. The curve follows the steep line at first, bends near "
       "t = 0.03, and then runs parallel to the line of the first mode.")


@figure("n9-pne-log-convex", size=(WIDE * 0.95, 2.4), aspect="auto", alt=ALT)
def log_convex(c):
    c.axes(0, T, -7.2, 0.4, xlabel="t", ylabel="", xticks=[0.02, 0.04, 0.06, 0.08], yticks=[-6, -4, -2, 0],
           origin=(0, -7.2), over=0.003, zero="")
    c.function(lambda t: -L1 * t, 0, T, n=2, color="series1", width=1.0)
    c.function(lambda t: -L3 * t, 0, T, n=2, color="series2", width=1.0)
    c.function(mixture, 0, T, n=300, color="ink", width=1.3)
    c.label((0.055, -L1 * 0.055), r"\sqrt2 \sin \pi x", pos="below left", size="footnotesize", color="series1", gap=3)
    c.label((0.05, -L3 * 0.05), r"\sqrt2 \sin 3\pi x", pos="below left", size="footnotesize", color="series2", gap=4)
    c.label((0.055, mixture(0.055)), "mixture", pos="above right", size="footnotesize", gap=3, math=False)
