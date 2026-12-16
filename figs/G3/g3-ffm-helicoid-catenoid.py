"""G3, Chapter 4, fig:ffm-helicoid-catenoid.

The surfaces x_t = cos(t) c + sin(t) h of eq:ffm-family, with the catenoid c(u, v) = (cosh v cos u, cosh v sin u, v)
and the helicoid h(u, v) = (sinh v sin u, -sinh v cos u, u), on 0 <= u <= 2 pi and |v| <= 1.2, for t = 0, pi/8,
pi/4, 3 pi/8 and pi/2.

The method: each surface is drawn as shaded faces in the order of depth. The program checks at a few points that
every x_t has E = G = cosh^2 v and F = 0, as prop:ffm-helicoid-catenoid states.
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from mhb.figlib import FULL, figure

TS = [k * math.pi / 8 for k in range(5)]


def cat(u, v):
    return np.array([math.cosh(v) * math.cos(u), math.cosh(v) * math.sin(u), v])


def hel(u, v):
    return np.array([math.sinh(v) * math.sin(u), -math.sinh(v) * math.cos(u), u])


def member(t):
    return lambda u, v: math.cos(t) * cat(u, v) + math.sin(t) * hel(u, v)


for t in TS:
    for u, v in ((0.3, -1.0), (2.0, 0.4), (4.5, 1.1)):
        xu, xv = partials(member(t), u, v)
        c2 = math.cosh(v) ** 2
        assert abs(xu @ xu - c2) < 1e-8 and abs(xu @ xv) < 1e-8 and abs(xv @ xv - c2) < 1e-8
ALT = ("Five surfaces in a row. The first is a catenoid, a waisted tube around a vertical axis. In the next three the "
       "tube opens along a vertical cut and twists, and the last is one turn of a helicoid, a spiral ramp around a "
       "vertical axis.")


@figure("g3-ffm-helicoid-catenoid", size=(FULL, 2.2), panels=5, share=False, view=(-60, 15), alt=ALT)
def family(*axs):
    for ax, t in zip(axs, TS):
        s = Scene(ax)
        s.surface(grid(member(t), 0, 2 * math.pi, -1.2, 1.2, 40, 12), color="accent", edge="accent", width=0.05,
                  k=(0.2, 0.85))
        s.draw()
