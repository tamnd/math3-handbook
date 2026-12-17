"""G4, Chapter 2, fig:tgt-opening.

Two panels. (a) The unit sphere S^2 with square patches of its tangent planes at three points on the side that faces
the eye, each patch orthogonal to its point and each point marked. (b) The real projective plane as the closed disc
whose opposite boundary points are one point, with arrows that show the gluing: no surrounding space gives it planes.

The program checks that each patch is orthogonal to its point (the frame is orthonormal and orthogonal to p), that
the three points face the eye, and that the gluing pairs boundary points at the distance 2.
"""

import math

import numpy as np

from g4kit import Scene, grid, patch, sphere, tangent_frame
from mhb.figlib import FULL, figure

AZ, EL = -55.0, 22.0
EYE = np.array([math.cos(math.radians(EL)) * math.cos(math.radians(AZ)),
                math.cos(math.radians(EL)) * math.sin(math.radians(AZ)), math.sin(math.radians(EL))])
POINTS = [sphere(math.radians(AZ) + du, dv) for du, dv in ((-0.15, 1.0), (-0.75, -0.05), (0.55, -0.25))]
for p in POINTS:
    e1, e2 = tangent_frame(p)
    assert abs(np.linalg.norm(p) - 1) < 1e-12
    assert max(abs(e1 @ p), abs(e2 @ p), abs(e1 @ e2)) < 1e-12
    assert abs(np.linalg.norm(e1) - 1) < 1e-12 and abs(np.linalg.norm(e2) - 1) < 1e-12
    assert p @ EYE > 0.5
for t in np.linspace(0, 2 * math.pi, 13):
    q = np.array([math.cos(t), math.sin(t)])
    assert abs(np.linalg.norm(q - (-q)) - 2) < 1e-12

S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
ALT = ("Two panels. On the left, a shaded sphere with three small flat squares touching it at three marked points, "
       "one near the top and two near the middle, each square lying flat against the sphere. On the right, a disc "
       "labelled R P 2 whose boundary carries pairs of arrows that show opposite points glued.")


@figure("g4-tgt-opening", size=(FULL, 2.2), panels=2, view=(AZ, EL), share=False, ratios=(1.2, 1), alt=ALT)
def opening(a, b):
    s = Scene(a)
    s.surface(S, color="series4", edge="series4", width=0.05, k=(0.3, 0.85))
    s.draw()
    # each patch lies in front of the ball, since the eye is on the side of the tangent plane away from the ball
    s = Scene(a)
    for p in POINTS:
        e1, e2 = tangent_frame(p)
        s.surface(patch(p, e1, e2, 0.42, 1), color="series1", edge="series1", width=0.5, k=(0.55, 0.7), opacity=0.8)
        s.dot(p, r=0.035)
    s.draw()
    a.label((0, 0, -1.05), "S^2", pos="below")
    b.region([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 120)], color="series3", k=0.75)
    b.circle((0, 0), 1, color="ink", width=0.8)
    for t0 in (0.35, 0.35 + math.pi):
        b.arrow((math.cos(t0), math.sin(t0)), (math.cos(t0 + 0.5), math.sin(t0 + 0.5)), color="ink", width=0.8)
    for t0 in (1.95, 1.95 + math.pi):
        b.arrow((math.cos(t0), math.sin(t0)), (math.cos(t0 + 0.45), math.sin(t0 + 0.45)), color="series4", width=0.8)
        b.arrow((math.cos(t0 + 0.2), math.sin(t0 + 0.2)), (math.cos(t0 + 0.6), math.sin(t0 + 0.6)), color="series4",
                width=0.8)
    b.label((0, -1.15), r"\mathbb{R}P^2", pos="below")
