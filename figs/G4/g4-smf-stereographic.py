"""G4, Chapter 1, fig:smf-stereographic.

(a) The unit sphere with the north pole N, a point p and the line from N through p, which meets the plane z = 0 at
the point u = phi_N(p) = (x, y)/(1 - z); the line from the south pole S through p meets the plane at
phi_S(p) = (x, y)/(1 + z). (b) The section of (a) by the plane through N, S and p: the two images lie on one ray
from 0, at the distances r and 1/r.

The program checks phi_N(phi_N^{-1}(u)) = u, that phi_S(p) = phi_N(p)/|phi_N(p)|^2 at 300 random points of the
sphere, and that the two images in (b) have the product of distances 1.
"""

import math

import numpy as np

from g4kit import Scene, grid, inversion, sphere, stereo_north, stereo_north_inv, stereo_south
from mhb.figlib import FULL, figure

rng = np.random.default_rng(2)
for _ in range(300):
    p = rng.normal(size=3)
    p /= np.linalg.norm(p)
    u = stereo_north(p)
    assert np.allclose(stereo_north_inv(u), p, atol=1e-9)
    assert np.allclose(stereo_south(p), inversion(u), atol=1e-9)

A = 0.6                                      # the latitude of p in (b)
P2 = np.array([math.cos(A), math.sin(A)])    # p in the section
UN = P2[0] / (1 - P2[1])
US = P2[0] / (1 + P2[1])
assert abs(UN * US - 1) < 1e-12
p3 = sphere(0.9, 0.45)
uN, uS = stereo_north(p3), stereo_south(p3)
S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
ALT = ("Two panels. On the left, a sphere stands with its centre in a horizontal plane, drawn as a grey square. A "
       "line from the north pole N passes through a point p of the sphere and meets the plane at the point phi N of "
       "p; a line from the south pole S through p meets the plane at phi S of p, nearer the centre. On the right, "
       "the same in a section: a unit circle, a horizontal axis, the poles N and S, and the two lines through p, "
       "which meet the axis at the distances r and 1 over r from the centre.")


@figure("g4-smf-stereographic", size=(FULL, 2.4), panels=2, view=(-60, 20), share=False, ratios=(1.2, 1), alt=ALT)
def stereo(a, b):
    L = 2.3
    # The eye is above the plane: first the lower half of the sphere, then the plane, then the upper half.
    for lower in (True, False):
        s = Scene(a)
        s.surface(S, color="series4", edge="series4", width=0.04, k=(0.7, 0.93), opacity=0.55,
                  skip=lambda i, j: (j < 9) != lower)
        s.draw()
        if lower:
            a.polygon3([(-L, -L, 0), (L, -L, 0), (L, L, 0), (-L, L, 0)], fill="muted", k=0.88, opacity=0.6)
    s = Scene(a)
    N, So = np.array([0, 0, 1.0]), np.array([0, 0, -1.0])
    qN = np.array([uN[0], uN[1], 0])
    qS = np.array([uS[0], uS[1], 0])
    s.curve([N, qN], color="series1", width=0.8, bias=0.5)
    s.curve([So, p3], color="series3", width=0.8, bias=0.5)
    for q, col in ((N, "ink"), (So, "ink"), (p3, "ink"), (qN, "series1"), (qS, "series3")):
        s.dot(q, r=0.06, color=col, bias=0.6)
    s.draw()
    a.label(N, "N", pos="above")
    a.label(So, "S", pos="below")
    a.label(p3, "p", pos="above right", halo=True)
    a.label(qN, r"\varphi_N(p)", pos="below right", color="series1")
    a.label(qS, r"\varphi_S(p)", pos="left", color="series3", gap=5, halo=True)
    b.circle((0, 0), 1, color="series4", width=1.0)
    b.segment((-0.6, 0), (UN + 0.4, 0), color="ink", width=0.5)
    b.segment((0, 1), (UN, 0), color="series1", width=0.8)
    b.segment((0, -1), P2, color="series3", width=0.8)
    for q in ((0, 1), (0, -1), P2):
        b.point(q)
    b.point((UN, 0), color="series1")
    b.point((US, 0), color="series3")
    b.point((0, 0), r=1.2)
    b.label((0, 1), "N", pos="above left")
    b.label((0, -1), "S", pos="below left")
    b.label(P2, "p", pos="above right")
    b.label((UN, 0), "r", pos="below", color="series1")
    b.label((US, 0), "1/r", pos="below", color="series3", halo=True)
