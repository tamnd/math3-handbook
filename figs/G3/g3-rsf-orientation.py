"""G3, Chapter 3, fig:rsf-orientation.

Left: the unit sphere with the outward unit normal N(p) = p at points of three parallels. Right: the open Moebius
band r(u, v) of eq:surf-mobius for |v| < 1/2 and the unit chart normal N(u, 0)/2 at nine points of the centre
circle u = 0, pi/4, ..., 2 pi. The first and the last arrow start at the same point (2, 0, 0) and point in opposite
directions.

The method: the program checks r(u + 2 pi, v) = r(u, -v), that the chart normal of the band is the cross product
r_u x r_v of N2, 2 (cos u sin(u/2), sin u sin(u/2), -cos(u/2)) on the centre circle, and that N(2 pi, 0) = -N(0, 0).
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from mhb.figlib import FULL, figure


def mobius(u, v):
    c = 2 + v * math.cos(u / 2)
    return np.array([c * math.cos(u), c * math.sin(u), v * math.sin(u / 2)])


def sphere(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


for u in np.linspace(-3, 9, 13):
    for v in (-0.4, 0.1, 0.3):
        assert np.allclose(mobius(u + 2 * math.pi, v), mobius(u, -v))
    xu, xv = partials(mobius, u, 0.0)
    exact = 2 * np.array([math.cos(u) * math.sin(u / 2), math.sin(u) * math.sin(u / 2), -math.cos(u / 2)])
    assert np.allclose(np.cross(xu, xv), exact, atol=1e-8)


def band_normal(u):
    xu, xv = partials(mobius, u, 0.0)
    n = np.cross(xu, xv)
    return n / np.linalg.norm(n)


assert np.allclose(band_normal(2 * math.pi), -band_normal(0.0), atol=1e-8)
ALT = ("Two panels. Left: a sphere with short arrows pointing straight out of it at many points. Right: a Moebius "
       "band, a twisted ring, with arrows normal to it along its centre circle. Two arrows start at the same point of "
       "the centre circle, one pointing up and one pointing down.")


@figure("g3-rsf-orientation", size=(FULL, 2.3), panels=2, ratios=(0.8, 1.2), share=False, view=(-60, 30), alt=ALT)
def orient(a, b):
    s = Scene(a)
    s.surface(grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18), color="accent", edge="accent",
              width=0.05, k=(0.35, 0.85))
    for lat, n in ((-0.6, 8), (0.0, 10), (0.6, 8)):
        for u in np.linspace(0, 2 * math.pi, n + 1)[:-1]:
            p = sphere(u, lat)
            if p @ s.cam.eye > 0.1:                  # the normals on the visible side only
                s.arrow(p, 1.45 * p, color="ink", width=0.7, bias=0.05)
    s.arrow((0, 0, 1), (0, 0, 1.45), color="ink", width=0.7)
    s.draw()
    t = Scene(b)
    t.surface(grid(mobius, 0, 2 * math.pi, -0.5, 0.5, 60, 6), color="muted", edge="muted", width=0.05,
              k=(0.45, 0.92))
    t.curve([mobius(u, 0) for u in np.linspace(0, 2 * math.pi, 121)], color="ink", width=0.6, bias=0.04)
    us = np.linspace(0, 2 * math.pi, 9)
    for i, u in enumerate(us):
        p = mobius(u, 0)
        col = "accent" if i in (0, len(us) - 1) else "ink"
        t.arrow(p, p + 0.7 * band_normal(u), color=col, width=0.9 if col == "accent" else 0.7,
                bias=0.5 if col == "accent" else 0.05)
    t.draw()
    p0 = mobius(0, 0)
    b.label(p0 + 0.7 * band_normal(0), r"\mathbf{N}(0, 0)", pos="right", color="accent")
    b.label(p0 + 0.7 * band_normal(2 * math.pi), r"\mathbf{N}(2\pi, 0)", pos="right", gap=30, color="accent")
