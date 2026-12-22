"""C8, Chapter 10, fig:larn-period. The period of the pendulum against the energy, in two ways.

The curve is T = 4 K(kappa) with kappa^2 = (1 + E)/2 for E < 1 and T = 2 kappa_1 K(kappa_1) with kappa_1^2 = 2/(1 + E)
for E > 1, with K by the arithmetic-geometric mean. The dots are 2 pi dI/dE by central differences of the areas. The
program asserts that they agree to 1e-6.
"""

import math

import numpy as np
from larnkit import ellip_k, pendulum_action

from mhb.figlib import figure, style


def period(e):
    if e < 1:
        return 4 * ellip_k(math.sqrt((1 + e) / 2))
    x = math.sqrt(2 / (1 + e))
    return 2 * x * ellip_k(x)


DOTS = []
for e in (-0.8, -0.4, 0.0, 0.4, 0.8, 0.95, 1.05, 1.2, 1.5, 2.0, 2.5):
    h = 1e-4 if abs(e - 1) > 0.3 else 1e-5
    d = 2 * math.pi * (pendulum_action(e + h, 400) - pendulum_action(e - h, 400)) / (2 * h)
    assert abs(d - period(e)) < 1e-6, e
    DOTS.append((e, d))
assert abs(period(-1 + 1e-9) - 2 * math.pi) < 1e-6 and abs(period(0) - 7.416299) < 5e-7
LEFT = [(1 - u, period(1 - u)) for u in np.geomspace(1.999, 4e-4, 160)]
RIGHT = [(1 + u, period(1 + u)) for u in np.geomspace(1e-7, 1.75, 240)]
TOP = 17.0

ALT = ("The period T over the energy E. For E from -1 to 1 a curve rises slowly from 2 pi and then very steeply near "
       "the dashed vertical line E = 1. To the right of the line a curve falls steeply and then slowly. Dots lie on "
       "both curves.")


@figure("c8-larn-period", size=(4.5, 2.5), aspect="auto", alt=ALT)
def periods(c):
    c.axes(-1.15, 2.9, 0, TOP + 0.5, xlabel="E", ylabel="T", xticks=(-1, 1, 2), yticks=(2 * math.pi, 10, 15),
           yticklabels=(r"2\pi", "10", "15"), zero="0", origin=(-1.15, 0))
    c.segment((1, 0), (1, TOP), color="muted", width=style.CTRL, dash="dashed")
    c.path([p for p in LEFT if p[1] < 14], color="accent", width=style.CURVE)
    c.path([p for p in RIGHT if p[1] < 14], color="accent", width=style.CURVE)
    for p in DOTS:
        c.point(p, color="ink", r=1.6)
