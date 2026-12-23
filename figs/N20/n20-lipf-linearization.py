"""N20, Chapter 2, fig:lipf-linearization. A bowl over the unit square, in sixteen nearly linear pieces.

f(x) = (x1, x2, |x|^2 / 2). For x and y in a cell with the center c the ratio |f(x) - f(y)| / |T_c (x - y)| depends only on the
midpoint p of x and y: its square is (|v|^2 + (p.v)^2) / (|v|^2 + (c.v)^2). The program checks this formula, computes the
largest factor over a grid of midpoints in each cell, and finds it below 1.1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 4
CENTERS = [((2 * i + 1) / (2 * N), (2 * j + 1) / (2 * N)) for i in range(N) for j in range(N)]


def h(x, y):
    return (x * x + y * y) / 2


def factor(c, p):
    """The smallest t with 1/t <= |Df(p) v| / |Df(c) v| <= t for all v."""
    A, B = np.eye(2) + np.outer(p, p), np.eye(2) + np.outer(c, c)
    w = np.linalg.eigvals(np.linalg.solve(B, A)).real
    return max(math.sqrt(max(w)), 1 / math.sqrt(min(w)))


rng = np.random.default_rng(1)
for _ in range(50):
    a, b = rng.random(2), rng.random(2)
    p, w = (a + b) / 2, a - b
    assert math.isclose((h(*a) - h(*b)) ** 2 + w @ w, w @ w + (p @ w) ** 2)
WORST = max(factor(c, (c[0] + s, c[1] + t)) for c in CENTERS for s in np.linspace(-1 / 8, 1 / 8, 9)
            for t in np.linspace(-1 / 8, 1 / 8, 9))
assert math.isclose(WORST, 1.092, abs_tol=5e-4) and WORST < 1.1


def flat(c, x, y):
    """The point of the tangent plane of the surface at the center c."""
    return (x, y, h(*c) + c[0] * (x - c[0]) + c[1] * (y - c[1]))


for c in CENTERS:
    x, y = c[0] + 0.07, c[1] - 0.11
    assert math.isclose(h(x, y) - flat(c, x, y)[2], (0.07 ** 2 + 0.11 ** 2) / 2)
ALT = ("Two panels. (a) The unit square cut into 16 equal cells, with a dot at the center of each. (b) A surface that rises "
       "from one corner of the square to the opposite one, with the curves over the cell lines. Sixteen flat shaded tiles lie "
       "just under it, and at the borders of the cells they do not quite meet.")


@figure("n20-lipf-linearization", size=(FULL * 0.95, 2.4), panels=2, share=False, view=(-55, 26), alt=ALT)
def draw(one, two):
    e = 1 / (2 * N)
    for i, c in enumerate(CENTERS):
        one.region([(c[0] - e, c[1] - e), (c[0] + e, c[1] - e), (c[0] + e, c[1] + e), (c[0] - e, c[1] + e)],
                   color="accent", k=0.8 if (i // N + i) % 2 else 0.65)
        one.point(c, r=1.2)
    for k in range(N + 1):
        one.segment((k / N, 0), (k / N, 1), color="ink", width=0.7)
        one.segment((0, k / N), (1, k / N), color="ink", width=0.7)
    one.label((0, 0), "0", pos="below left", size="footnotesize")
    one.label((1, 0), "1", pos="below", size="footnotesize")
    one.label((0, 1), "1", pos="left", size="footnotesize")
    one.label((0.5, 0), "x_1", pos="below", size="scriptsize", gap=3)
    one.label((0, 0.5), "x_2", pos="left", size="scriptsize", gap=3)
    for i, c in enumerate(CENTERS):
        two.polygon3([flat(c, c[0] + s * e, c[1] + t * e) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))],
                     fill="accent", k=0.8 if (i // N + i) % 2 else 0.65, opacity=1.0, edge=None)
    for k in range(N + 1):
        s = np.linspace(0, 1, 25)
        two.path([(k / N, t, h(k / N, t)) for t in s], color="ink", width=0.7)
        two.path([(t, k / N, h(t, k / N)) for t in s], color="ink", width=0.7)
    for p, q in (((0, 0, 0), (1, 0, 0)), ((1, 0, 0), (1, 1, 0))):
        two.path([p, q], color="muted", width=0.5, dash="dashed")
    for p in ((1, 0), (1, 1)):
        two.path([(*p, 0), (*p, h(*p))], color="muted", width=0.5, dash="dashed")
    two.label((0.5, 0, 0), "x_1", pos="below left", size="scriptsize", gap=3)
    two.label((1, 0.5, 0), "x_2", pos="below right", size="scriptsize", gap=3)
    two.label((1, 1, 0.55), "x_3", pos="right", size="scriptsize", gap=3)
