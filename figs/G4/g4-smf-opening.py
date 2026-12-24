"""G4, Chapter 1, fig:smf-opening.

Four panels, one for each test space of the chapter. (a) The unit sphere S^2. (b) The torus of revolution with the
radii 2 and 0.75. (c) The real projective plane as the closed unit disc whose boundary points p and -p are one point:
two arrows of the same kind on opposite arcs show the gluing, and one pair of glued points is marked. (d) The group
SO(3) as the closed ball of radius pi, a rotation being the vector t n of its axis n and angle t; the boundary
points t n and -t n with t = pi are the same rotation.

The program checks that the rotations by pi about n and about -n agree, that the rotation of the vector t n fixes n,
and that the gluing of the disc pairs boundary points at the distance 2.
"""

import math

import numpy as np

from g4kit import Scene, grid, rotation, sphere, torus
from mhb.figlib import FULL, figure

rng = np.random.default_rng(1)
for _ in range(100):
    n = rng.normal(size=3)
    n /= np.linalg.norm(n)
    assert np.allclose(rotation(n, math.pi), rotation(-n, math.pi), atol=1e-12)
    t = rng.uniform(0, math.pi)
    assert np.allclose(rotation(n, t) @ n, n, atol=1e-12)
    a = rng.uniform(0, 2 * math.pi)
    p = np.array([math.cos(a), math.sin(a)])
    assert abs(np.linalg.norm(p - (-p)) - 2) < 1e-12

S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
T = grid(lambda u, v: torus(u, v, 2.0, 0.75), 0, 2 * math.pi, 0, 2 * math.pi, 48, 20)
ALT = ("Four panels in a row. A shaded sphere labelled S squared. A shaded torus labelled T squared. A disc labelled "
       "R P 2 whose boundary carries arrows that show opposite points glued, with one pair of opposite points "
       "marked p and minus p. A ball drawn as a circle with an equator, labelled S O 3, with an arrow from the centre "
       "and a dashed diameter whose two ends are marked as the same rotation.")


@figure("g4-smf-opening", size=(FULL, 1.7), panels=4, view=(-55, 22), share=False, ratios=(1, 1.45, 1, 1), alt=ALT)
def opening(a, b, c, d):
    s = Scene(a)
    s.surface(S, color="series4", edge="series4", width=0.05, k=(0.3, 0.85))
    s.draw()
    a.label((0, 0, -1.05), "S^2", pos="below", gap=6)
    s = Scene(b)
    s.surface(T, color="series2", edge="series2", width=0.05, k=(0.3, 0.85))
    s.draw()
    b.label((0, 0, -1.65), "T^2", pos="below", gap=6)
    # (c) the disc with antipodal gluing; 2D points pass the camera unchanged
    c.region([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 120)], color="series3", k=0.75)
    c.circle((0, 0), 1, color="ink", width=0.8)
    for t0 in (0.35, 0.35 + math.pi):
        c.arrow((math.cos(t0), math.sin(t0)), (math.cos(t0 + 0.5), math.sin(t0 + 0.5)), color="ink", width=0.8)
    for t0 in (1.95, 1.95 + math.pi):
        c.arrow((math.cos(t0), math.sin(t0)), (math.cos(t0 + 0.45), math.sin(t0 + 0.45)), color="series4", width=0.8)
        c.arrow((math.cos(t0 + 0.2), math.sin(t0 + 0.2)), (math.cos(t0 + 0.6), math.sin(t0 + 0.6)), color="series4",
                width=0.8)
    q = (math.cos(-0.9), math.sin(-0.9))
    c.point(q, "p", pos="below right")
    c.point((-q[0], -q[1]), "-p", pos="above left")
    c.segment(q, (-q[0], -q[1]), color="muted", width=0.4, dash="dashed")
    c.label((0, -1.15), r"\mathbb{R}P^2", pos="below")
    # (d) the ball of radius pi
    s = Scene(d)
    ts = np.linspace(0, 2 * math.pi, 121)
    s.curve([(math.pi * math.cos(t), math.pi * math.sin(t), 0) for t in ts], color="muted", width=0.5)
    cam = d.camera
    rim = [math.pi * (math.cos(t) * cam.right + math.sin(t) * cam.up) for t in ts]
    d.path(rim, color="ink", width=0.8)
    n = np.array([0.3, -0.5, 0.81])
    n /= np.linalg.norm(n)
    s.arrow((0, 0, 0), 2.0 * n, color="series4", width=1.0)
    s.dot(math.pi * n, r=0.12, color="series1")
    s.dot(-math.pi * n, r=0.12, color="series1")
    s.curve([math.pi * n, -math.pi * n], color="series1", width=0.5, dash="dashed")
    s.dot((0, 0, 0), r=0.09)
    s.draw()
    d.label(2.0 * n, r"t\mathbf{n}", pos="right", color="series4", gap=6, halo=True)
    d.label(math.pi * n, r"\pi\mathbf{n}", pos="above right")
    d.label(-math.pi * n, r"-\pi\mathbf{n}", pos="below left")
    d.label((0, 0, -math.pi - 0.3), r"SO(3)", pos="below")
