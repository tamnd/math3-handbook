"""G4, Chapter 5, fig:vff-escape.

The solutions x(t) = x0 / (1 - x0 t) of x' = x^2 in the (t, x)-plane, for x0 = -2, -1, -1/2, 0, 1/2, 1 and 2,
each drawn on its maximal interval near the window: (-inf, 1/x0) for x0 > 0 and (1/x0, inf) for x0 < 0. The dashed
vertical lines t = 1/x0 for x0 = 1/2, 1 and 2 are the times at which the solutions leave every bounded set.

The program checks the differential equation x' = x^2 at sample points by a central difference, and the initial
values x(0) = x0.
"""

import numpy as np

from mhb.figlib import FULL, figure

X0 = [-2.0, -1.0, -0.5, 0.0, 0.5, 1.0, 2.0]


def sol(x0, t):
    return x0 / (1 - x0 * t)


for x0 in X0:
    assert sol(x0, 0.0) == x0
    for t in np.linspace(-2.5, 2.5, 11):
        if 1 - x0 * t > 0.05:
            d = (sol(x0, t + 1e-6) - sol(x0, t - 1e-6)) / 2e-6
            assert abs(d - sol(x0, t) ** 2) < 1e-4 * (1 + sol(x0, t) ** 2)
YMAX = 4.0
ALT = ("A graph with the time t across and x upward. Seven curves cross the vertical axis at heights from minus 2 to "
       "2. The curves above the axis rise steeply and shoot up along dashed vertical lines at t = 1/2, 1 and 2; the "
       "curves below the axis come up steeply from far below on the left and level off toward zero on the right.")


@figure("g4-vff-escape", size=(FULL * 0.7, 2.4), alt=ALT)
def escape(a):
    a.view(-3.2, 3.2, -YMAX - 0.2, YMAX + 0.4)
    a.axes(-3, 3, -YMAX, YMAX, xlabel="t", ylabel="x", xticks=[-2, -1, 1, 2], yticks=[-2, 2],
           xticklabels=["-2", "-1", "", ""], halo=True)
    # the labels 1 and 2 go above the axis, where no curve passes
    for t in (1, 2):
        a.label((t, 0), str(t), pos="above right", size="footnotesize", gap=2.6)
    for x0 in X0:
        if x0 > 0:
            ts = np.linspace(-3, (1 - x0 / (YMAX + 0.3)) / x0, 300)
        elif x0 < 0:
            ts = np.linspace((1 - x0 / (-YMAX - 0.1)) / x0, 3, 300)
        else:
            ts = np.linspace(-3, 3, 2)
        col = "series1" if x0 > 0 else ("series2" if x0 < 0 else "ink")
        a.path([(t, sol(x0, t)) for t in ts], color=col, width=0.9)
        a.point((0, x0), r=1.3)
        if x0 > 0:
            a.segment((1 / x0, -YMAX), (1 / x0, YMAX + 0.3), color="muted", width=0.5, dash="dashed")
