"""G3, Chapter 6, fig:gcv-compact.

Left: the closed surface rho = 1 + 0.4 max(0, <n, d>)^8 in spherical coordinates, where n is the unit direction
and d = (cos 0.3 cos 0.52, cos 0.3 sin 0.52, sin 0.3): a unit sphere with a smooth bump toward d. Its farthest
point from the origin is p0 = 1.4 d, and the sphere of radius 1.4 about the origin (drawn by its equator and by the
circle where it meets the plane of the section) contains the surface and touches it at p0
(thm:gcv-compact-elliptic). Right: the section of both by the plane through the origin, p0 and the z-axis. Near p0
the section lies inside the circle of radius r = 1.4, so it bends at least as much as the circle: its normal
curvature is at most -1/r.

The method: the program checks on a grid of directions that rho <= 1.4 with equality only at d, and that the
curvature of the section at p0, by central differences, is at least 1/1.4.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure

D = np.array([math.cos(0.3) * math.cos(0.52), math.cos(0.3) * math.sin(0.52), math.sin(0.3)])
RMAX = 1.4


def rho(n):
    return 1 + 0.4 * max(0.0, float(n @ D)) ** 8


def body(u, v):
    n = np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])
    return rho(n) * n


def ball(u, v):
    return RMAX * np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


# the plane of the section: spanned by E1 = D and E2, a unit vector orthogonal to D in the plane of D and the z-axis
E1 = D
E2 = np.array([0, 0, 1.0]) - D[2] * D
E2 /= np.linalg.norm(E2)


def section(t):
    n = math.cos(t) * E1 + math.sin(t) * E2
    return rho(n) * np.array([math.cos(t), math.sin(t)])


for u in np.linspace(0, 2 * math.pi, 73):
    for v in np.linspace(-1.5, 1.5, 31):
        n = body(u, v) / np.linalg.norm(body(u, v))
        assert rho(n) <= RMAX + 1e-12 and (rho(n) < RMAX - 1e-9 or np.linalg.norm(n - D) < 1e-6)
h = 1e-3
p, q, r = section(-h), section(0), section(h)
d1, d2 = (r - p) / (2 * h), (r - 2 * q + p) / h ** 2
kappa = abs(d1[0] * d2[1] - d1[1] * d2[0]) / np.linalg.norm(d1) ** 3
assert kappa >= 1 / RMAX and abs(q[0] - RMAX) < 1e-12
ALT = ("Two panels. Left: a ball with a rounded bump on one side, inside a larger sphere drawn by a few circles; the "
       "tip of the bump touches the large sphere at one marked point. Right: a flat cut through the same picture: "
       "a closed curve with a bump inside a circle, touching it at the marked point, where the curve bends more "
       "sharply than the circle.")
T = np.linspace(0, 2 * math.pi, 361)


@figure("g3-gcv-compact", size=(FULL, 2.4), panels=2, share=False, view=(-60, 20), alt=ALT)
def compact(a, b):
    s = Scene(a)
    s.surface(grid(body, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 72, 36), color="accent", edge="accent",
              width=0.03, k=(0.25, 0.85))
    equator = [ball(u, 0) for u in T]
    cut = [RMAX * (math.cos(t) * E1 + math.sin(t) * E2) for t in T]
    for c, style in ((equator, dict(color="muted", width=0.4)), (cut, dict(color="ink", width=0.5))):
        for i in range(0, len(c) - 1, 4):                       # short pieces, so that each is drawn in depth order
            s.curve(c[i:i + 5], bias=0.02, **style)
    s.dot(RMAX * D, r=0.05, color="ink", bias=0.5)
    s.draw()
    a.label(RMAX * D, r"\mathbf{p}_0", pos="right", size="footnotesize")
    b.camera = None
    b.path([tuple(RMAX * np.array([math.cos(t), math.sin(t)])) for t in T], color="ink", width=0.5)
    b.region([tuple(section(t)) for t in T], color="accent", k=0.8, edge="accent")
    b.segment((0, 0), (RMAX, 0), color="muted", width=0.5)
    b.point((0, 0), label=r"\mathbf{0}", pos="left")
    b.point((RMAX, 0), label=r"\mathbf{p}_0", pos="right")
    b.label((RMAX / 2, 0), "r", pos="below", size="footnotesize")
