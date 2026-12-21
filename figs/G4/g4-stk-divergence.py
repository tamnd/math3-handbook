"""G4, Chapter 9, fig:stk-divergence.

Three panels for the cap example of the divergence theorem on S^2. (a) The unit sphere with the field
Y = grad z = e3 - z p drawn as arrows on its visible side, the cap z >= 0.3 shaded darker, and its boundary circle.
(b) The graph of div Y = -2z against z in [-1, 1]. (c) The two sides of the divergence theorem for the cap z >= c,
against c in [-1, 1]: the integral of -2z over the cap as a curve, the flux of Y through the edge as dots, both
equal to -2 pi (1 - c^2), with c = 0.3 marked.

The program checks div Y = -2z at sample points, as the trace of the ambient derivative of Y on an orthonormal
frame of the tangent plane, and for c = 0.3 that a sum over a latitude-longitude grid of -2z dA and a sum over the
boundary circle of <Y, N> ds both equal -2 pi (1 - c^2), with N = -e_north the outward normal of the cap.
"""

import math

import numpy as np

from g4kit import Scene, grid, sphere, tangent_frame
from mhb.figlib import FULL, figure

E3 = np.array([0.0, 0.0, 1.0])
C = 0.3


def field(p):
    return E3 - p[2] * p


rng = np.random.default_rng(9)
for _ in range(6):
    p = rng.normal(size=3)
    p /= np.linalg.norm(p)
    e1, e2 = tangent_frame(p)
    div = sum(e @ (-(e[2]) * p - p[2] * e) for e in (e1, e2))
    assert abs(div + 2 * p[2]) < 1e-12


def side(c):
    return -2 * math.pi * (1 - c * c)


vs = np.linspace(math.asin(C), math.pi / 2, 2001)
lhs = np.trapezoid([-2 * math.sin(v) * 2 * math.pi * math.cos(v) for v in vs], vs)
r = math.sqrt(1 - C * C)
ts = np.linspace(0, 2 * math.pi, 401)
flux = np.trapezoid([field(np.array([r * math.cos(t), r * math.sin(t), C]))
                     @ -tangent_frame(np.array([r * math.cos(t), r * math.sin(t), C]))[1] * r for t in ts], ts)
assert abs(lhs - side(C)) < 1e-5 and abs(flux - side(C)) < 1e-9
SPH = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 24, 12)
ALT = ("Three panels. On the left, a sphere with arrows that run from the south pole up to the north pole, and a "
       "darker cap at the top bounded by a circle. In the middle, a falling straight line, the graph of minus two "
       "z. On the right, a curve that dips to minus two pi at zero, with dots on the curve and a mark at 0.3.")
SIZE, RATIOS = (FULL, 2.0), (1.1, 1, 1)


@figure("g4-stk-divergence", size=SIZE, panels=3, ratios=RATIOS, view=(-60, 18), share=False, alt=ALT)
def divergence(a, b, c):
    s = Scene(a)
    m, n = SPH.shape[0] - 1, SPH.shape[1] - 1
    for i in range(m):
        for j in range(n):
            q = np.array([SPH[i, j], SPH[i + 1, j], SPH[i + 1, j + 1], SPH[i, j + 1]])
            k = 35 if q.mean(axis=0)[2] >= C else 8
            s.items.append((s.depth(q.mean(axis=0)), "face", (q, f"series1!{k}", "muted", 0.05, None)))
    ring = [np.array([r * math.cos(t), r * math.sin(t), C]) for t in np.linspace(0, 2 * math.pi, 145)]
    for p0, p1 in zip(ring[:-1], ring[1:]):
        if (p0 + p1) @ s.cam.eye > 0:
            s.curve([p0, p1], color="ink", width=0.9, bias=0.2)
    eye = s.cam.eye
    for v in np.linspace(-1.2, 1.2, 7)[:-1]:
        for u in np.linspace(0, 2 * math.pi, 13)[:-1]:
            p = sphere(u, v)
            if p @ eye < 0.15:
                continue
            y = field(p)
            s.arrow(p, p + 0.3 * y, bias=0.1, color="series2", width=0.7)
    s.draw()
    b.axes(-1, 1, -1, 1, xlabel="z", ylabel="", xticks=(-1, 1), yticks=(-1, 1), yticklabels=("-2", "2"), over=0.5)
    b.path([(-1, 1), (1, -1)], color="series1", width=1.0)
    b.label((0.5, -0.5), r"-2z", pos="right", gap=3.0, size="footnotesize", color="series1")
    c.axes(-1, 1, -2, 0.2, xlabel="c", ylabel="", xticks=(-1, C, 1), yticks=(-2,), xticklabels=("-1", "0.3", "1"),
           yticklabels=(r"-2\pi",), origin=(0, 0), over=0.3, halo=True)
    c.path([(x, side(x) / math.pi) for x in np.linspace(-1, 1, 121)], color="series1", width=1.0)
    for x in np.linspace(-0.9, 0.9, 7):
        c.point((x, side(x) / math.pi), color="series2", r=1.5)
    c.path([(C, 0), (C, side(C) / math.pi)], color="muted", width=0.6, dash="dashed")
    c.point((C, side(C) / math.pi), color="ink", r=1.8)
