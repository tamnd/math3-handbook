"""G4, Chapter 1, fig:smf-torus-charts.

The four angle charts of the torus of revolution with the radii 2 and 0.75. A chart takes a point to its angles
(u, v), with u in an open interval (a, a + 2 pi) and v in (b, b + 2 pi) for a, b in {0, pi}. Its domain is the
torus minus the circle u = a and the circle v = b; each panel shades the domain of one chart and draws the two
circles that it leaves out.

The program checks that each point of the torus lies in the domain of some chart, and that on the overlap of two
charts the change of angles is a translation by 0 or 2 pi in each angle, so its Jacobian is the identity.
"""

import itertools
import math

import numpy as np

from g4kit import Scene, grid, torus
from mhb.figlib import FULL, figure

CHARTS = list(itertools.product((0.0, math.pi), (0.0, math.pi)))


def angles(p, a, b):
    """The angles of p in the chart with the cuts at u = a and v = b."""
    x, y, z = p
    u = math.atan2(y, x)
    r = math.hypot(x, y) - 2.0
    v = math.atan2(z, r)
    u = (u - a) % (2 * math.pi) + a
    v = (v - b) % (2 * math.pi) + b
    return u, v


rng = np.random.default_rng(4)
for _ in range(300):
    u, v = rng.uniform(0, 2 * math.pi, size=2)
    p = torus(u, v)
    inside = [(a, b) for a, b in CHARTS if (u - a) % (2 * math.pi) > 1e-9 and (v - b) % (2 * math.pi) > 1e-9]
    assert inside
    for c1, c2 in itertools.combinations(inside, 2):
        d = np.subtract(angles(p, *c1), angles(p, *c2))
        assert all(min(abs(x), abs(abs(x) - 2 * math.pi)) < 1e-9 for x in d)

P = grid(lambda u, v: torus(u, v), 0, 2 * math.pi, 0, 2 * math.pi, 48, 20)
UC = [(i + 0.5) * 2 * math.pi / 48 for i in range(48)]
VC = [(j + 0.5) * 2 * math.pi / 20 for j in range(20)]
ALT = ("Four tori in a row. On each, most of the surface is shaded, and two circles are drawn in black: one circle "
       "around the tube and one circle around the hole. The four panels leave out the four choices of the two "
       "circles, at the angle 0 or pi in each direction.")


def near(t, a, w):
    return min(abs(t - a), 2 * math.pi - abs(t - a)) < w



def back(ax, u, v):
    """True for a face of the torus whose outer normal at (u, v) points well away from the eye: it is hidden."""
    n = np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])
    return float(n @ ax.camera.eye) < -0.2


@figure("g4-smf-torus-charts", size=(FULL, 1.25), panels=4, view=(-60, 35), alt=ALT)
def charts(*axs):
    for ax, (a, b) in zip(axs, CHARTS):
        s = Scene(ax)
        s.surface(P, color="accent", edge="accent", width=0.04, k=(0.3, 0.85),
                  skip=lambda i, j: back(ax, UC[i], VC[j]),
                  colors=lambda i, j: "muted" if near(UC[i], a, 0.14) or near(VC[j], b, 0.33) else "accent")
        ts = np.linspace(0, 2 * math.pi, 65)
        s.curve([torus(a, t) for t in ts], color="ink", width=0.8, bias=0.15)
        s.curve([torus(t, b) for t in ts], color="ink", width=0.8, bias=0.15)
        s.draw()
        A = "0" if a == 0 else r"\pi"
        B = "0" if b == 0 else r"\pi"
        ax.caption = rf"$u\neq {A}$, $v\neq {B}$"
