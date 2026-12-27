"""N23, Chapter 4, fig:taub-division. The division of transforms with a partition of unity by triangles.

k^(xi) = 2/(1 + 4 pi^2 xi^2) is the transform of e^(-|x|). The thin curve is 0.75 (1 - 4 xi^2)^2 on [-1/2, 1/2] and 0
outside: it stands for a transform g^ that is 0 outside [-A, A] with A = 1/2. The triangles have the centers m eta with
eta = A/4 = 1/8 and -4 <= m <= 4, and the half-width eta. The program checks that their sum is 1 on [-A, A]. They are
drawn below the axis with a smaller height.
"""

import math

from mhb.figlib import FULL, figure

A, ETA = 0.5, 0.125
BASE, TOP = -1.15, 0.7


def k_hat(x):
    return 2 / (1 + 4 * math.pi ** 2 * x * x)


def g_hat(x):
    return 0.75 * (1 - 4 * x * x) ** 2 if abs(x) < A else 0.0


def tri(x, m):
    return max(0.0, 1 - abs(x - m * ETA) / ETA)


for _i in range(-200, 201):
    assert abs(sum(tri(A * _i / 200, m) for m in range(-4, 5)) - 1) < 1e-12
assert k_hat(0) == 2 and k_hat(A) > 0.18

ALT = ("The thick curve has the height 2 at 0, falls on both sides and stays above 0. The thin curve is lower at 0 "
       "and is 0 outside the interval from -A to A. Below the axis there are nine triangles of the same size with "
       "centers in equal distances from -A to A. Each triangle begins at the center of the one before it.")


@figure("n23-taub-division", size=(FULL * 0.85, 2.8), aspect="auto", alt=ALT)
def division(c):
    c.axes(-0.95, 0.95, 0, 2.1, xlabel=r"\xi", ylabel="", xticks=[-A, A], xticklabels=["-A", "A"], yticks=[],
           over=0.06, zero="")
    c.label((0, 2), "2", pos="above left", size="footnotesize", gap=3)
    c.function(k_hat, -0.95, 0.95, color="series1", width=1.6)
    c.function(g_hat, -A, A, color="series2", width=0.8)
    c.segment((-0.95, 0), (-A, 0), color="series2", width=0.8)
    c.segment((A, 0), (0.93, 0), color="series2", width=0.8)
    for x in (-A, A):
        c.segment((x, BASE), (x, -0.42), color="muted", width=0.5, dash="dotted")
    c.segment((-0.95, BASE), (0.95, BASE), color="muted", width=0.5)
    for m in range(-4, 5):
        c.polyline([((m - 1) * ETA, BASE), (m * ETA, BASE + TOP), ((m + 1) * ETA, BASE)], color="series3", width=0.9)
    for m, name in ((-4, r"-4\eta"), (-1, r"-\eta"), (0, "0"), (1, r"\eta"), (4, r"4\eta")):
        c.tick((m * ETA, BASE), (0, 1))
        c.label((m * ETA, BASE), name, pos="below", size="scriptsize", gap=3)
    c.label((0.13, k_hat(0.13)), r"\hat k", pos="above right", size="scriptsize", color="series1", gap=4)
    c.label((-0.3, g_hat(-0.3)), r"\hat g", pos="below right", size="scriptsize", color="series2", gap=4)
