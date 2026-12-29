"""C17, Chapter 5, fig:mxmn-yosida. The Yosida approximations of the sign operator A = d|.|.

A x = {-1} for x < 0, A 0 = [-1, 1], A x = {1} for x > 0. The resolvent J_{lambda A} is soft thresholding at
lambda, so A_lambda x = (x - J_{lambda A} x)/lambda = max(-1, min(1, x/lambda)). Each A_lambda is
(1/lambda)-Lipschitz, and A_lambda x tends to the element of least norm of A x as lambda decreases.
"""

import numpy as np

from mhb.figlib import FULL, figure

LAMS = (1.0, 0.5, 0.25)
COLORS = ("series1", "series2", "series3")


def soft(x, lam):
    return float(np.sign(x) * max(abs(x) - lam, 0.0))


def yosida(x, lam):
    return max(-1.0, min(1.0, x / lam))


for lam in LAMS:
    for x in np.linspace(-2, 2, 81):
        assert abs((x - soft(x, lam)) / lam - yosida(x, lam)) < 1e-12
    for x in np.linspace(-2, 2, 41):                    # (1/lambda)-Lipschitz
        for y in np.linspace(-2, 2, 41):
            assert abs(yosida(x, lam) - yosida(y, lam)) <= abs(x - y) / lam + 1e-12
assert yosida(0.0, 0.25) == 0.0 and yosida(0.3, 0.25) == 1.0

ALT = ("A black step graph: the level -1 for negative x, a vertical segment at x = 0 from -1 to 1, and the level "
       "1 for positive x. Three coloured ramps go through the origin and join the levels -1 and 1 at x = -lambda "
       "and x = lambda, for lambda = 1, 0.5 and 0.25. The steeper ramps lie closer to the vertical segment. A key "
       "in the upper left names the three colours.")


@figure("c17-mxmn-yosida", size=(FULL, 2.4), alt=ALT)
def yosida_fig(c):
    c.view(-2.3, 2.3, -1.45, 1.6)
    c.axes(-2.1, 2.1, -1.3, 1.4, xticks=[-1, 1], yticks=(), zero="", over=0.0)
    c.label((0, 1.0), "1", pos="left", gap=4)
    c.label((0, -1.0), "-1", pos="right", gap=4)
    c.path([(-2.0, -1.0), (0, -1.0), (0, 1.0), (2.0, 1.0)], color="ink", width=2.2)
    for lam, col in zip(LAMS, COLORS):
        c.path([(-2.0, -1.0), (-lam, -1.0), (lam, 1.0), (2.0, 1.0)], color=col, width=1.0)
    for i, (lam, col) in enumerate(zip(LAMS, COLORS)):
        y = 1.15 - 0.3 * i
        c.segment((-2.0, y), (-1.65, y), color=col, width=1.0)
        c.label((-1.6, y), r"\lambda = " + f"{lam:g}", pos="right", gap=2)
    c.label((1.0, -0.65), r"\partial \lvert \cdot \rvert", pos="center")
