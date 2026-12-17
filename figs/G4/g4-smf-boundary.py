"""G4, Chapter 1, fig:smf-boundary.

Boundary charts. (a) The closed unit disc with the piece 0.5 < r <= 1, |theta| < 0.8 near the boundary point (1, 0)
shaded. (b) Its image under the chart (x, y) -> (theta, 1 - r) in the closed upper half-plane: a rectangle that
touches the edge y = 0, which is the image of the boundary arc. (c) The solid torus with a patch of its boundary
torus shaded. (d) The closed upper half-space with the image of a boundary chart of (c), the box
(u, v, b - rho), whose bottom face lies in the plane z = 0.

The program checks that the disc chart takes the boundary circle to the edge y = 0 and the interior to y > 0, and
that it is one to one on the piece with the inverse (theta, s) -> (1 - s)(cos theta, sin theta).
"""

import math

import numpy as np

from g4kit import Scene, grid, torus
from mhb.figlib import FULL, figure

W, R0 = 0.8, 0.5


def chart(p):
    x, y = p
    return np.array([math.atan2(y, x), 1 - math.hypot(x, y)])


def chart_inv(q):
    t, s = q
    return (1 - s) * np.array([math.cos(t), math.sin(t)])


rng = np.random.default_rng(7)
for _ in range(300):
    t = rng.uniform(-W, W)
    assert abs(chart((math.cos(t), math.sin(t)))[1]) < 1e-12
    r = rng.uniform(R0, 1)
    p = r * np.array([math.cos(t), math.sin(t)])
    q = chart(p)
    assert np.allclose(chart_inv(q), p, atol=1e-12) and q[1] >= -1e-12
    if r < 1 - 1e-9:
        assert q[1] > 0


def piece(n=30):
    out = [(R0 * math.cos(t), R0 * math.sin(t)) for t in np.linspace(-W, W, n)]
    return out + [(math.cos(t), math.sin(t)) for t in np.linspace(W, -W, n)]


P = grid(lambda u, v: torus(u, v, 2.0, 0.75), 0, 2 * math.pi, 0, 2 * math.pi, 48, 20)
UC = [(i + 0.5) * 2 * math.pi / 48 for i in range(48)]
VC = [(j + 0.5) * 2 * math.pi / 20 for j in range(20)]
ALT = ("Four panels. A disc with a shaded piece at its right edge. An arrow to a half-plane, where the piece becomes "
       "a shaded rectangle resting on the boundary line. A solid torus with a shaded patch on its surface. A box "
       "resting on the floor of a half-space, the image of a chart of the solid torus.")


@figure("g4-smf-boundary", size=(FULL, 1.6), panels=4, view=(-55, 25), share=False, ratios=(1, 1.1, 1.5, 1.1), alt=ALT)
def boundary(a, b, c, d):
    a.region([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 120)], color="muted", k=0.85)
    a.region(piece(), color="accent", k=0.45, edge="accent")
    a.circle((0, 0), 1, color="ink", width=0.9)
    a.point((1, 0), "p", pos="right")
    a.label((0, -1.05), r"\overline{D}", pos="below")
    b.region([(-1.3, 0), (1.3, 0), (1.3, 1.2), (-1.3, 1.2)], color="muted", k=0.85)
    b.region([(-W, 0), (W, 0), (W, 1 - R0), (-W, 1 - R0)], color="accent", k=0.45, edge="accent")
    b.segment((-1.3, 0), (1.3, 0), color="ink", width=0.9)
    b.point((0, 0), r"\varphi(p)", pos="below")
    b.label((0, 1.2), r"\mathbb{H}^2", pos="below")
    s = Scene(c)
    s.surface(P, color="muted", edge="muted", width=0.04, k=(0.45, 0.9),
              colors=lambda i, j: "accent" if abs(UC[i] - 5.0) < 0.5 and abs(VC[j] - 1.2) < 0.8 else "muted")
    s.draw()
    c.caption = "the solid torus"
    d.polygon3([(-1.2, -1.2, 0), (1.2, -1.2, 0), (1.2, 1.2, 0), (-1.2, 1.2, 0)], fill="muted", k=0.8, opacity=0.6)
    lo, hi = np.array([-0.5, -0.6, 0]), np.array([0.5, 0.6, 0.5])

    def corner(i, j, k):
        return np.array([(lo, hi)[i][0], (lo, hi)[j][1], (lo, hi)[k][2]])

    for f in ([corner(0, 0, 1), corner(1, 0, 1), corner(1, 1, 1), corner(0, 1, 1)],
              [corner(1, 0, 0), corner(1, 1, 0), corner(1, 1, 1), corner(1, 0, 1)],
              [corner(0, 0, 0), corner(1, 0, 0), corner(1, 0, 1), corner(0, 0, 1)]):
        d.polygon3(f, fill="accent", k=0.55, opacity=0.85, edge="accent")
    d.label((0, 0, 1.0), r"\mathbb{H}^3", pos="above")
