"""G3, Chapter 4, fig:ffm-loxodrome.

Left: the loxodrome theta = tan(beta) psi(phi) with beta = 75 degrees on the unit sphere (eq:ffm-loxodrome), for the
latitudes between -87 and 87 degrees, with the meridians every 30 degrees. Right: the part in the northern hemisphere
seen from above the north pole, the points (cos phi cos theta, cos phi sin theta), inside the equator.

The method: the sphere is drawn as shaded faces in the order of depth, with the curves on it. The program checks the
angle beta with the meridians, and that the length of the polygon through the points is close to
(phi_1 - phi_0) / cos(beta), the length found in exr:ffm-loxodrome-length.
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from mhb.figlib import FULL, figure

BETA = math.radians(75)
TB = math.tan(BETA)
PM = math.radians(87)


def sphere(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def psi(phi):
    return math.log(math.tan(math.pi / 4 + phi / 2))


PHIS = np.linspace(-PM, PM, 4001)
PTS = np.array([sphere(TB * psi(p), p) for p in PHIS])
for k in range(200, 4000, 400):
    w = PTS[k + 1] - PTS[k - 1]
    m = partials(sphere, TB * psi(PHIS[k]), PHIS[k])[1]
    assert abs(w @ m / np.linalg.norm(w) - math.cos(BETA)) < 1e-4
assert abs(np.linalg.norm(np.diff(PTS, axis=0), axis=1).sum() - 2 * PM / math.cos(BETA)) < 1e-4
NORTH = [(q[0], q[1]) for q in PTS if q[2] >= 0]
ALT = ("Two panels. Left: a sphere with meridians and a curve that spirals around it from the south pole to the "
       "north pole, crossing each meridian at the same angle of 75 degrees and winding ever more tightly near the "
       "poles. Right: the northern half seen from above, a spiral that winds inward toward the pole at the centre of "
       "a circle.")


@figure("g3-ffm-loxodrome", size=(FULL, 2.5), panels=2, share=False, view=(-60, 18), alt=ALT)
def loxodrome(a, b):
    s = Scene(a)
    S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 48, 24)
    s.surface(S, color="accent", edge="accent", width=0.02, k=(0.15, 0.55))
    for k in range(12):
        s.curve([sphere(k * math.pi / 6, p) for p in np.linspace(-math.pi / 2, math.pi / 2, 49)], color="muted",
                width=0.3)
    s.curve([sphere(t, 0) for t in np.linspace(0, 2 * math.pi, 97)], color="muted", width=0.3)
    s.curve(PTS[::4], color="ink", width=0.8, bias=0.05)
    s.draw()
    b.circle((0, 0), 1, color="muted", width=0.5)
    for k in range(12):
        t = k * math.pi / 6
        b.path([(0, 0), (math.cos(t), math.sin(t))], color="light", width=0.4)
    b.path(NORTH, color="ink", width=0.8)
    b.point((0, 0), r=1.2)
    b.label((0, 0), r"\mathbf{n}", pos="above right", size="footnotesize", halo=True)
