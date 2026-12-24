"""G9, Chapter 10, fig:exot-twisted. Two discs with a twist, an extension of the twist, and the extension by rays.

The map of the circle is phi(t) = t + K sin t. In (b) the disc has the map (r, t) -> (r, t + K s(r) sin t), where s has a continuous
derivative, is 0 near the center and 1 at the boundary. In (c) it is (r, t) -> (r, phi(t)). The program checks that phi has a positive
derivative and that the map in (b) is the identity near the center.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

K = 0.75
RAYS = np.arange(12) * math.pi / 6
fine = np.linspace(0, 2 * math.pi, 721)
assert (1 + K * np.cos(fine)).min() > 0


def s(r):
    t = np.clip((r - 0.25) / 0.65, 0, 1)
    return t * t * (3 - 2 * t)


assert s(np.array([0.0, 0.2])).max() == 0 and s(np.array(1.0)) == 1


def point(c, r, t):
    return np.stack([c[0] + r * np.cos(t), c[1] + r * np.sin(t)], axis=-1)


ALT = ("Three panels. First two discs with twelve marks on each boundary. The marks of the second disc are crowded on the left. An arrow goes "
       "from the first to the second. Then a disc with twelve lines from the center to crowded marks, ten of them bent, and an arrow to a "
       "disc with straight, equally spaced rays. Then a disc with twelve straight rays from the center to the crowded marks.")


def disc(ax, c, colour, R=1.0):
    ax.circle(c, R, color="ink", width=1.1, fill=tint(colour, 0.85))


def marks(ax, c, angles, colour, R=1.0):
    for i, t in enumerate(angles):
        p = point(c, R, np.array(t))
        ax.point(p, color="ink" if i == 0 else colour, r=2.2 if i == 0 else 1.6)


@figure("g9-exot-twisted", size=(FULL, 2.9), panels=3, share=True, alt=ALT)
def twisted(a, b, c):
    up, down = (0, 1.3), (0, -1.3)
    r = np.linspace(0, 1, 41)
    turned = RAYS + K * np.sin(RAYS)
    for ax in (a, b, c):
        ax.view(-1.5, 1.75, -2.65, 2.65)
    disc(a, up, "series1")
    disc(a, down, "series2")
    marks(a, up, RAYS, "series1")
    marks(a, down, turned, "series2")
    a.label(up, "D_1", pos="center", color="series1")
    a.label(down, "D_2", pos="center", color="series2")
    a.path([(1.1, 0.75), (1.32, 0.3), (1.32, -0.3), (1.1, -0.75)], color="ink", width=1.0, arrow="->", smooth=True)
    a.label((1.28, 0), r"\varphi", pos="right", gap=4)

    disc(b, up, "series2")
    disc(b, down, "series2")
    for t in RAYS:
        b.path(point(up, r, t + K * s(r) * math.sin(t)), color="series2", width=0.8)
        b.path(point(down, r[[0, -1]], np.array([t, t])), color="series2", width=0.8)
    marks(b, up, turned, "series2")
    marks(b, down, RAYS, "series2")
    b.path([(1.1, 0.75), (1.32, 0.3), (1.32, -0.3), (1.1, -0.75)], color="ink", width=1.0, arrow="->", smooth=True)
    b.label((1.28, 0), r"\Phi^{-1}", pos="right", gap=6)

    disc(c, (0, 0), "series2")
    for t in turned:
        c.path(point((0, 0), r[[0, -1]], np.array([t, t])), color="series2", width=0.8)
    for q in (0.33, 0.66):
        c.circle((0, 0), q, color="muted", width=0.5)
    marks(c, (0, 0), turned, "series2")
    c.point((0, 0), color="ink", r=2.4)
