"""G16, Chapter 8, fig:cntc-gray. The isotopy of Gray's theorem for cos(2 pi z) dx + sin(2 pi z) dy + t dz on T^3.

The program asserts that the edges of the patches in (a) are in the kernel of alpha_0, that their images under the
derivative of psi_t are in the kernel of alpha_t, and that the tangent of the helix is in the kernel too.
"""

import math

import numpy as np

from mhb.figlib import figure

T, H, V = 1.0, 0.15, 0.085
form = lambda z, t: np.array([math.cos(2 * math.pi * z), math.sin(2 * math.pi * z), t])


def psi(x, t):
    a = 2 * math.pi * x[2]
    return np.array([x[0] - t / (2 * math.pi) * math.sin(a), x[1] + t / (2 * math.pi) * math.cos(a), x[2]])


def dpsi(z, t):
    a = 2 * math.pi * z
    return np.array([[1, 0, -t * math.cos(a)], [0, 1, -t * math.sin(a)], [0, 0, 1]])


ZS = [0.125 * k for k in range(9)]
patches = {0.0: [], T: []}
for z in ZS:
    a = 2 * math.pi * z
    u, v = np.array([-math.sin(a), math.cos(a), 0]), np.array([0.0, 0, 1])
    for t in patches:
        D = dpsi(z, t)
        e, x = 1e-5, np.array([0.0, 0, z])
        assert np.allclose(D @ v, (psi(x + e * v, t) - psi(x - e * v, t)) / (2 * e), atol=1e-8)
        assert abs(form(z, t) @ D @ u) < 1e-12 and abs(form(z, t) @ D @ v) < 1e-12
        c, p, q = psi(x, t), H * (D @ u), V * (D @ v) / np.linalg.norm(D @ v) * (1 if t == 0 else 1.2)
        patches[t].append([c + p + q, c - p + q, c - p - q, c + p - q])

ALT = ("Two panels. On the left small upright rectangles sit on a vertical line and turn around it from the bottom to "
       "the top. On the right the line has become a helix, and the rectangles are tilted so that the helix runs along "
       "each of them.")


@figure("g16-cntc-gray", size=(4.6, 3.1), panels=2, view=(-62, 16), target=(0, 0, 0.5), alt=ALT)
def draw(a, b):
    zz = np.linspace(-0.12, 1.12, 90)
    for c, t in ((a, 0.0), (b, T)):
        if t:
            c.segment3((0, 0, -0.12), (0, 0, 1.12), color="muted", width=0.5, dash="dashed")
        pts = [psi(np.array([0, 0, z]), t) for z in zz]
        for p, q in zip(pts, pts[1:]):
            c.segment3(p, q, color="series2", width=1.4)
        for poly in patches[t]:
            c.polygon3(poly, fill="series1", k=0.6, opacity=0.8, edge="ink", width=0.5)
        c.view(-0.42, 0.42, -0.68, 0.68)
    a.caption = r"$\xi_0$ along a line"
    b.caption = r"$\xi_t$ along the helix"
