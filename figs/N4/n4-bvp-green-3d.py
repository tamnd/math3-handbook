"""N4, Chapter 7, fig:bvp-green-3d. The level curves of the Green's function G(t, s) of -y'' on the unit square.

On the triangle t <= s the level curve G = c is t = c/(1 - s), and on t >= s it is s = c/(1 - t). The two arcs meet on
the diagonal where t(1 - t) = c. The program checks that the points of each drawn curve have G = c to 1e-12 and that
the curves close up on the diagonal.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure, style


def G(t, s):
    return t * (1 - s) if t <= s else s * (1 - t)


LEVELS = [0.02, 0.06, 0.1, 0.15, 0.2, 0.24]


def level(c):
    """The closed level curve G = c as a list of points (t, s)."""
    lo = (1 - math.sqrt(1 - 4 * c)) / 2
    hi = 1 - lo
    ss = np.linspace(lo, hi, 200)
    upper = [(c / (1 - s), s) for s in ss]  # t <= s, from (lo, lo) to (hi, hi)
    tt = np.linspace(hi, lo, 200)
    lower = [(t, c / (1 - t)) for t in tt]  # t >= s, from (hi, hi) back to (lo, lo)
    return upper + lower


for c in LEVELS:
    pts = level(c)
    for t, s in pts:
        assert abs(G(t, s) - c) < 1e-12, (c, t, s)
    assert math.dist(pts[0], pts[-1]) < 1e-12 and abs(pts[199][0] - pts[200][0]) < 1e-12

ALT = ("A unit square with t across and s up, and a dashed diagonal from the lower left to the upper right corner. "
       "Six closed level curves surround the centre of the square. Each is pointed where it crosses the diagonal, "
       "and the innermost one, at level 0.24, is a small loop around the centre, where G has its largest value 1/4.")
H_IN = 2.4


@figure("n4-bvp-green-3d", size=(HALF, H_IN), aspect="equal", alt=ALT)
def green3d(c):
    c.view(-0.12, 1.14, -0.12, 1.14)
    c.axes(0, 1.06, 0, 1.06, xlabel="t", ylabel="s", xticks=[0.5, 1], yticks=[0.5, 1], over=0.05)
    c.path([(1, 0), (1, 1), (0, 1)], color="muted", width=style.CTRL)
    c.segment((0, 0), (1, 1), color="muted", width=style.CTRL, dash="dashed")
    for k, lv in enumerate(LEVELS):
        c.path(level(lv), color="series1", width=style.VECTOR if k % 2 else style.CURVE, closed=True)
    for lv in (0.02, 0.06, 0.1, 0.15, 0.2):
        r = math.sqrt(lv)
        c.label((r, 1 - r), f"{lv}", pos="center", size="scriptsize", color="series1", halo=True)
