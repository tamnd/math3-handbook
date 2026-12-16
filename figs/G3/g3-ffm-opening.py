"""G3, Chapter 4, fig:ffm-opening.

Left: the unit sphere with the meridians and parallels every 15 degrees and the loxodrome with the course
beta = 60 degrees, theta = tan(beta) psi(phi), where psi(phi) = ln tan(pi/4 + phi/2) (eq:ffm-loxodrome). Right: the
images on Mercator's chart (theta, psi(phi)) of eq:ffm-mercator, for the latitudes up to 75 degrees.

The method: the sphere is drawn as shaded faces in the order of depth, with the curves on it. The program checks that
the loxodrome meets each meridian at the angle beta on the sphere, and that its image on the chart lies on one line.
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from mhb.figlib import FULL, figure

BETA = math.radians(60)
TB = math.tan(BETA)
PHI_MAX = math.atan(math.sinh(math.pi / TB))     # where the loxodrome reaches theta = +-pi


def sphere(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def psi(phi):
    return math.log(math.tan(math.pi / 4 + phi / 2))


def lox(phi):
    return TB * psi(phi), phi


PHIS = np.linspace(-PHI_MAX, PHI_MAX, 241)
for phi in PHIS[1:-1:20]:
    h = 1e-6
    a, b = lox(phi - h), lox(phi + h)
    w = (sphere(*b) - sphere(*a)) / (2 * h)
    m = partials(sphere, lox(phi)[0], phi)[1]          # the direction of the meridian
    assert abs(w @ m / np.linalg.norm(w) - math.cos(BETA)) < 1e-6
XY = np.array([(t, psi(p)) for t, p in (lox(p) for p in PHIS)])
assert np.allclose(XY[:, 0], TB * XY[:, 1])
assert abs(abs(XY[0, 0]) - math.pi) < 1e-9
LATS = [math.radians(d) for d in range(-75, 76, 15)]
LONS = [math.radians(d) for d in range(-180, 180, 15)]
ALT = ("Two panels. Left: a sphere with a grid of meridians and parallels and a curve that winds from near the south "
       "pole to near the north pole, crossing every meridian at the same angle. Right: Mercator's chart, a rectangle "
       "with vertical meridians and horizontal parallels whose spacing grows toward the top and the bottom, and the "
       "same curve drawn as one straight slanted line.")


@figure("g3-ffm-opening", size=(FULL, 2.6), panels=2, ratios=(0.8, 1.2), share=False, view=(-60, 20), alt=ALT)
def opening(a, b):
    s = Scene(a)
    S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 48, 24)
    s.surface(S, color="accent", edge="accent", width=0.02, k=(0.15, 0.55))
    for lon in LONS:
        s.curve([sphere(lon, p) for p in np.linspace(-math.pi / 2, math.pi / 2, 49)], color="muted", width=0.3)
    for lat in LATS:
        s.curve([sphere(t, lat) for t in np.linspace(0, 2 * math.pi, 97)], color="muted", width=0.3)
    s.curve([sphere(*lox(p)) for p in PHIS], color="ink", width=0.9, bias=0.05)
    s.draw()
    top = psi(LATS[-1])
    for lon in LONS + [math.pi]:
        b.path([(lon, -top), (lon, top)], color="light" if lon not in (-math.pi, math.pi) else "muted", width=0.4)
    for lat in LATS:
        b.path([(-math.pi, psi(lat)), (math.pi, psi(lat))], color="muted" if lat in (LATS[0], LATS[-1]) else "light",
               width=0.4)
    b.path([(-math.pi, 0), (math.pi, 0)], color="muted", width=0.6)
    b.path(XY, color="ink", width=0.9)
    b.label((math.pi, 0), r"0^\circ", pos="right", size="footnotesize")
    for d in (30, 60, 75):
        b.label((math.pi, psi(math.radians(d))), f"{d}^\\circ", pos="right", size="footnotesize")
