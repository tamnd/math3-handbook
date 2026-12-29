"""F10, Chapter 6, fig:intl-ivt. The roots of 3v - v^3 = beta for beta in [-3, 3].

g(v) = 3v - v^3 decreases on (-inf, -1], increases on [-1, 1] and decreases on [1, inf). The program checks
g(1) = 2, g(-1) = -2, g(2) = -2 and g(-2) = 2, counts the roots of g(v) = beta on a grid of beta (three for
|beta| < 2, one for |beta| > 2), and checks that for beta < -2 the root is above 2 and for beta > 2 it is below -2.
The curve is drawn from samples v -> (g(v), v), in three branches split at v = -1 and v = 1.
"""

import numpy as np

from mhb.figlib import FULL, figure


def g(v):
    return 3 * v - v ** 3


assert (g(1), g(-1), g(2), g(-2)) == (2, -2, -2, 2)
for beta in np.linspace(-3, 3, 61):
    roots = [r.real for r in np.roots([-1, 0, 3, -beta]) if abs(r.imag) < 1e-9]
    if abs(beta) < 1.99:
        assert len(roots) == 3
    elif abs(beta) > 2.01:
        assert len(roots) == 1
        assert (roots[0] > 2) if beta < 0 else (roots[0] < -2)
VMAX = float(max(r.real for r in np.roots([-1, 0, 3, 3]) if abs(r.imag) < 1e-9))   # root of g(v) = -3
assert 2.1 < VMAX < 2.11

ALT = ("Axes with beta across and v up. An S-shaped curve: an upper branch from beta = -3, v about 2.1 to the turning "
       "point beta = 2, v = 1, a middle branch from there back to beta = -2, v = -1, and a lower branch from there to "
       "beta = 3, v about -2.1. Dashed vertical lines at beta = -2 and beta = 2. At beta = 2 an arrow goes down from "
       "the end of the upper branch to the lower branch at v = -2, marked jump.")


@figure("f10-intl-ivt", size=(FULL * 0.9, 2.8), alt=ALT)
def ivt(c):
    c.view(-3.8, 4.0, -2.7, 2.8)
    c.axes(-3.2, 3.2, -2.3, 2.3, xlabel="\\beta", ylabel="v", xticks=(-3, -2, 2, 3), yticks=(-2, -1, 1, 2))
    for v0, v1, col in ((1.0, VMAX, "accent"), (-1.0, 1.0, "muted"), (-VMAX, -1.0, "ink")):
        vs = np.linspace(v0, v1, 160)
        c.curve(np.column_stack([g(vs), vs]), color=col)
    for b in (-2.0, 2.0):
        c.helper((b, -2.3), (b, -0.5))
        c.helper((b, 0.05), (b, 2.3))
    c.point((2.0, 1.0), color="accent")
    c.point((2.0, -2.0), color="ink")
    c.arrow((2.15, 0.9), (2.15, -1.85), color="accent", width=0.6, dash="dashed")
    c.text((2.25, -0.45), "jump", pos="right", size="footnotesize", color="accent")
