"""N7, Chapter 2, fig:hilb-galerkin. Galerkin solutions of -u'' + u = 1, u(0) = u(1) = 0, with hats.

The exact solution is u(x) = 1 - cosh(x - 1/2)/cosh(1/2), with u(1/2) = 0.11318. With n hats of width 2h, h = 1/(n + 1),
the Galerkin matrix is tridiagonal with 2/h + 2h/3 on the diagonal and -1/h + h/6 beside it, and the right side is h at
each node. One hat gives u_1(1/2) = 3/26. Four hats give 0.073197 and 0.109073 at x = 1/5 and 2/5. The program solves
the systems, checks these numbers, and computes the error ||u - u_n|| in the norm of H_0^1 for n = 1, 2, 4, 9, 19,
which is close to 0.267 h.
"""

import math
from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import FULL, figure


def u(x):
    return 1 - math.cosh(x - 0.5) / math.cosh(0.5)


def du(x):
    return -math.sinh(x - 0.5) / math.cosh(0.5)


def galerkin(n):
    h = 1 / (n + 1)
    d, e = 2 / h + 2 * h / 3, -1 / h + h / 6
    A = np.diag([d] * n) + np.diag([e] * (n - 1), 1) + np.diag([e] * (n - 1), -1)
    return np.concatenate([[0.0], np.linalg.solve(A, np.full(n, h)), [0.0]])


def error(n, m=400):
    """||u - u_n|| in H_0^1: the L^2 norm of u' - u_n', by the midpoint rule on each cell."""
    c, h = galerkin(n), 1 / (n + 1)
    s = 0.0
    for i in range(n + 1):
        slope = (c[i + 1] - c[i]) / h
        s += sum((du(i * h + (k + 0.5) * h / m) - slope) ** 2 for k in range(m)) * h / m
    return math.sqrt(s)


assert abs(u(0.5) - 0.11318) < 5e-6
assert Fr(1, 2) / (Fr(2) / Fr(1, 2) + 2 * Fr(1, 2) / 3) == Fr(3, 26) and abs(galerkin(1)[1] - 3 / 26) < 1e-15
U4 = galerkin(4)
assert abs(U4[1] - 0.073197) < 5e-7 and abs(U4[2] - 0.109073) < 5e-7 and abs(U4[1] - U4[4]) < 1e-14
assert abs(u(0.2) - 0.072974) < 5e-7 and abs(u(0.4) - 0.108743) < 5e-7
NS = (1, 2, 4, 9, 19)
ERR = [(1 / (n + 1), error(n)) for n in NS]
assert all(0.2655 < e / h < 0.2675 for h, e in ERR)
assert abs(ERR[0][1] - 0.13294) < 5e-5

ALT = ("Two panels. Left: on the interval from 0 to 1, the solution u, an arch of height about 0.113, the broken line "
       "u_1 with one corner at x = 1/2 slightly above the arch, and the broken line u_4 with corners at the fifths, "
       "close to the arch. Right: five dots for the error against the step h, for h from 0.05 to 0.5, lying close to "
       "a dashed line through the origin with the slope 0.267.")


@figure("n7-hilb-galerkin", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def galerkin_fig(left, right):
    left.axes(0, 1.05, 0, 0.135, xlabel="x", ylabel="", xticks=[0.2, 0.4, 0.6, 0.8, 1], yticks=[0.05, 0.1],
              over=0.008, zero="")
    left.function(u, 0, 1, n=200, color="ink", width=1.2)
    c1, c4 = galerkin(1), galerkin(4)
    left.path([(i / 2, c1[i]) for i in range(3)], color="series1", width=0.9, dash="dashed")
    left.path([(i / 5, c4[i]) for i in range(6)], color="series2", width=0.9)
    for i in range(1, 5):
        left.point((i / 5, c4[i]), color="series2", r=1.3)
    left.label((0.5, c1[1]), "u_1", pos="above", size="scriptsize", color="series1", gap=2)
    left.label((0.8, c4[4]), "u_4", pos="right", size="scriptsize", color="series2", gap=3)
    left.label((0.12, u(0.12)), "u", pos="above left", size="scriptsize", gap=2)
    left.caption = "$u$, $u_1$ and $u_4$"
    right.axes(0, 0.55, 0, 0.15, xlabel="h", ylabel="", xticks=[0.1, 0.2, 0.3, 0.4, 0.5], yticks=[0.05, 0.1],
               over=0.01, zero="")
    right.segment((0, 0), (0.53, 0.267 * 0.53), color="muted", width=0.5, dash="dashed")
    for p in ERR:
        right.point(p, color="series1", r=1.6)
    right.label((0.5, 0.267 * 0.5), "0.267 h", pos="above left", size="scriptsize", color="muted", gap=3)
    right.caption = r"the error $\lVert u - u_n \rVert$ against $h$"
