"""G4, Chapter 11, fig:frb-spheres.

The foliation of R^3 minus 0 by spheres. (a) The spheres of radius 0.5, 1 and 1.5. The outer one is drawn as its
back half, the middle one with a cap toward the eye cut away, so that the inner one shows. Small squares of the
planes p^perp sit at points of the middle sphere. The middle sphere has a finer grid, so that the edge of the hole
is smooth. Faces hidden behind other faces are not drawn, which keeps the file small. (b) A flat chart: the coordinates (u, v, r), with u the
longitude, v the latitude and r the radius, turn the pieces of the three spheres with |u|, |v| <= 0.6 into three
parallel planes r = 0.5, 1, 1.5.

The program checks that each square is perpendicular to its point and has its centre on the middle sphere, and
that the chart map (u, v, r) -> r (cos v cos u, cos v sin u, sin v) has |x| = r.
"""

import math

import numpy as np

from g4kit import Scene, grid, patch, sphere, tangent_frame
from mhb.figlib import FULL, figure

RADII = (0.5, 1.0, 1.5)
SPH = [grid(lambda u, v, r=r: sphere(u, v, r), 0, 2 * math.pi, -math.pi / 2, math.pi / 2, n, n // 2)
       for r, n in zip(RADII, (24, 48, 24))]
for r in RADII:
    for u, v in ((0.3, 0.2), (2.0, -1.0), (-1.1, 0.7)):
        assert abs(np.linalg.norm(sphere(u, v, r)) - r) < 1e-12
RING = 0.32


def ring_squares(eye, n=7):
    """Points of the unit sphere with p . eye = RING, at n equal angles about the eye, with tangent frames."""
    eye = np.asarray(eye, float)
    f1 = np.cross(eye, (0.0, 0.0, 1.0))
    f1 /= np.linalg.norm(f1)
    f2 = np.cross(eye, f1)
    out = []
    for k in range(n):
        a = 2 * math.pi * (k + 0.5) / n
        p = RING * eye + math.sqrt(1 - RING**2) * (math.cos(a) * f1 + math.sin(a) * f2)
        e1, e2 = tangent_frame(p)
        assert abs(e1 @ p) < 1e-12 and abs(e2 @ p) < 1e-12 and abs(np.linalg.norm(p) - 1) < 1e-12
        out.append((p, e1, e2))
    return out


UV = 0.6
ALT = ("Two panels. On the left, three nested spheres: the outer one shows only its back half, the middle one has "
       "a round hole cut toward the viewer, through which the small inner sphere shows, and a few small square "
       "tiles touch the middle sphere around the hole. On the right, three parallel flat sheets stacked one above "
       "the other, labelled r = 0.5, 1 and 1.5.")


@figure("g4-frb-spheres", size=(FULL, 2.5), panels=2, view=(-55, 22), share=False, alt=ALT)
def spheres(a, b):
    s = Scene(a)
    eye = s.cam.eye

    def centre(P, i, j):
        return (P[i, j] + P[i + 1, j + 1]) / 2

    def hidden_middle(c):
        """The cap c > 0.7 is cut away. Of the back half, only the ring seen through the hole beside the inner
        sphere is visible, -0.9 < c < -0.62; the rest is hidden by the front half or by the inner sphere."""
        return c > 0.7 or -0.62 < c < -0.1 or c < -0.9

    s.surface(SPH[2], color="muted", edge="muted", width=0.05, k=(0.82, 0.94),
              skip=lambda i, j: centre(SPH[2], i, j) @ eye > -0.05)
    s.surface(SPH[1], color="series1", edge="series1", width=0.05, k=(0.7, 0.88),
              skip=lambda i, j: hidden_middle(centre(SPH[1], i, j) @ eye))
    s.surface(SPH[0], color="series2", edge="series2", width=0.05, k=(0.5, 0.8),
              skip=lambda i, j: centre(SPH[0], i, j) @ eye < -0.2)
    s.draw()
    for p, e1, e2 in ring_squares(eye):
        s.surface(patch(1.01 * p, e1, e2, 0.13, n=1), color="series3", edge="series3", width=0.4, k=(0.45, 0.6))
    s.draw()
    s = Scene(b)
    for r, col in zip(RADII, ("series2", "series1", "muted")):
        P = np.array([[[u, v, r] for v in np.linspace(-UV, UV, 5)] for u in np.linspace(-UV, UV, 5)])
        s.surface(P, color=col, edge=col, width=0.15, k=(0.55, 0.8), opacity=0.85)
    o = np.array([-0.9, -0.9, 0.3])
    for k, name in enumerate("uvr"):
        e = np.zeros(3)
        e[k] = 0.4
        s.arrow(o, o + e, color="muted", width=0.5)
        b.label(o + 1.3 * e, name, pos="center", color="muted", size="footnotesize")
    s.draw()
    for r in RADII:
        b.label(np.array([UV, UV, r]), f"r = {r:g}", pos="right", color="muted", size="scriptsize")
