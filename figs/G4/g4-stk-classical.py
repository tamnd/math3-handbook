"""G4, Chapter 9, fig:stk-classical.

Three panels, one for each classical case of Stokes's theorem. (a) A plane curve C from a to b, with an arrow in
its direction; the boundary of C is b with the sign + and a with the sign -. (b) A plane region D with a hole:
the outer curve r = 1.3 + 0.15 cos 3t runs counterclockwise and the inner circle, centre (0.25, 0.1) and radius
0.4, runs clockwise, so that D lies on the left of each. (c) The solid ellipsoid x^2/1.2^2 + y^2/0.9^2 + z^2/0.75^2
<= 1, with the outward unit normal at six points of its visible side.

The program checks that D lies on the left of the drawn tangent at sample points of both curves (the point
p + 0.05 J v is in D, J the rotation by a right angle, and p - 0.05 J v is not), and that the drawn normals of (c)
point out of the solid and face the eye.
"""

import math

import numpy as np

from g4kit import Scene, grid
from mhb.figlib import FULL, figure

CI, RI = np.array([0.25, 0.1]), 0.4


def outer(t):
    r = 1.3 + 0.15 * math.cos(3 * t)
    return np.array([r * math.cos(t), r * math.sin(t)])


def inner(t):
    return CI + RI * np.array([math.cos(t), math.sin(t)])


def in_d(q):
    t = math.atan2(q[1], q[0])
    return np.linalg.norm(q) < 1.3 + 0.15 * math.cos(3 * t) and np.linalg.norm(q - CI) > RI


def rot(w):
    return np.array([-w[1], w[0]])


H = 1e-5
for t in np.linspace(0, 2 * math.pi, 13)[:-1]:
    for f, sense in ((outer, 1), (inner, -1)):
        p = f(t)
        v = sense * (f(t + H) - f(t - H)) / (2 * H)
        v = v / np.linalg.norm(v)
        assert in_d(p + 0.05 * rot(v)) and not in_d(p - 0.05 * rot(v))
AX = np.array([1.2, 0.9, 0.75])


def ellipsoid(u, v):
    return AX * np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


ELL = grid(ellipsoid, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 24, 12)
NPTS = [(-2.2, -0.2), (-0.1, -0.2), (-2.5, 0.7), (0.2, 0.7), (-1.3, -0.6), (-1.0, 1.45)]
ALT = ("Three panels. On the left, a curve with an arrow from a hollow point a to a filled point b. In the middle, "
       "a shaded plane region with a round hole: arrows run counterclockwise on the outer edge and clockwise on "
       "the edge of the hole. On the right, a solid egg shape with arrows pointing outward from its surface.")
SIZE, RATIOS = (FULL, 2.0), (1, 1, 1)


def curve_arrows(ax, f, ts, sense, n=200):
    ax.path([tuple(f(t)) for t in np.linspace(0, 2 * math.pi, n)], color="ink", width=0.9)
    for t0 in ts:
        ax.path([tuple(f(t)) for t in np.linspace(t0, t0 + sense * 0.35, 10)], color="series2", width=1.0,
                arrow="->")


@figure("g4-stk-classical", size=SIZE, panels=3, ratios=RATIOS, view=(-60, 22), share=False, alt=ALT)
def classical(a, b, c):
    a.view(-1.6, 1.6, -1.6, 1.6)
    cur = [(x, 0.55 * math.sin(1.6 * x) + 0.15 * x) for x in np.linspace(-1.2, 1.2, 80)]
    a.path(cur, color="ink", width=1.0)
    a.arrow(cur[44], cur[47], color="series2", width=1.0)
    a.point(cur[0], color="ink", hollow=True)
    a.point(cur[-1], color="ink")
    a.label(cur[0], "a", pos="below", gap=2.5, size="footnotesize")
    a.label(cur[-1], "b", pos="above", gap=2.5, size="footnotesize")
    a.label(cur[30], "C", pos="below right", gap=2.5, size="footnotesize")
    b.view(-1.6, 1.6, -1.6, 1.6)
    ts = np.linspace(0, 2 * math.pi, 160)
    b.path([tuple(outer(t)) for t in ts] + [tuple(inner(t)) for t in ts[::-1]], color=None, closed=True,
           fill="series1!20")
    curve_arrows(b, outer, [0.5, 2.6, 4.7], 1)
    curve_arrows(b, inner, [1.2, 4.3], -1)
    b.label((-0.55, -0.6), "D", size="footnotesize")
    s = Scene(c)
    s.surface(ELL, color="series1", edge="muted", width=0.05, k=(0.3, 0.85))
    eye = s.cam.eye
    for u, v in NPTS:
        p = ellipsoid(u, v)
        n = p / AX ** 2
        n = n / np.linalg.norm(n)
        assert n @ p > 0 and 0.15 < n @ eye < 0.6
        s.arrow(p, p + 0.45 * n, bias=0.3, color="series2", width=1.0)
    s.draw()
