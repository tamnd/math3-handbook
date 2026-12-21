"""C4, Chapter 2, fig:cvxf-subgradients. Subgradients at a corner and at a smooth point.

(a) f(x) = |x| at 0: each line y = gx with -1 <= g <= 1 lies below the graph and touches it at 0, so the
subdifferential is [-1, 1]; five such lines, g = -1, -1/2, 0, 1/2, 1, are drawn. (b) f(x) = x^2/2 at x = 1: the only
line through (1, 1/2) below the graph is the tangent y = x - 1/2, so the subdifferential is {1}. The program checks on
a grid that the lines of (a) lie below |x|, that the tangent of (b) lies below x^2/2, and that the lines of slope
1 +- 0.1 through (1, 1/2) cross the graph."""

import numpy as np

from mhb.figlib import FULL, figure

G = (-1, -0.5, 0, 0.5, 1)
GRID = np.linspace(-2, 2, 4001)
assert all(abs(x) >= g * x for g in G for x in GRID)


def q(x):
    return 0.5 * x * x


assert all(q(x) >= x - 0.5 for x in GRID)
for g in (0.9, 1.1):
    assert any(q(x) < 0.5 + g * (x - 1) for x in GRID)

ALT = ("Two panels. (a) The V-shaped graph of |x| with five thin lines through the origin, from slope -1 to slope 1, "
       "all on or below the V. (b) The parabola x squared over two with its tangent line at x = 1, the only line "
       "through that point that stays below the parabola.")


@figure("c4-cvxf-subgradients", size=(FULL, 2.0), panels=2, alt=ALT)
def subgradients(a, b):
    a.view(-2.2, 2.4, -1.3, 2.3)
    a.axes(-2, 2, -1.2, 2.0, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[1], halo=("0",))
    for g in G:
        a.line((0, 0), (1, g), color="muted", width=0.5)
    a.curve([(-2, 2), (0, 0), (2, 2)])
    a.point((0, 0), color="accent")
    a.caption = r"$\partial \lvert x \rvert (0) = [-1, 1]$"
    b.view(-1.0, 2.4, -1.3, 2.3)
    b.axes(-0.9, 2, -1.2, 2.0, xlabel="x", ylabel="", xticks=[1], yticks=[1])
    b.line((1, 0.5), (2, 1.5), color="ink", width=0.7)
    b.function(q, -0.9, 2.0, ymax=2.0)
    b.point((1, 0.5), color="accent")
    b.caption = r"$\partial f(1) = \{ 1 \}$ for $f(x) = \frac12 x^2$"
