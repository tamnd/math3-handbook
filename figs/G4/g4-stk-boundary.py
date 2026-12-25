"""G4, Chapter 9, fig:stk-boundary.

Three panels. (a) The closed unit disc, with the outward normal N and the positive tangent v of the boundary
orientation at four boundary points, and arrows on the circle. (b) The annulus 1/2 <= |x| <= 1: the outer circle
runs counterclockwise and the inner circle clockwise; at one point of each the outward normal and the tangent are
drawn. (c) The solid cylinder x^2 + y^2 <= 1, 0 <= z <= 1.2: arrows on the top circle run counterclockwise seen from
above, on the bottom circle clockwise seen from above, and a small circle on the side turns counterclockwise seen
from outside.

The program checks det(N, v) = 1 at the drawn points of (a) and (b) (outward normal first), that the region lies
on the left of v (the point p + 0.1 J v, J the rotation by a right angle, is in the region), and for (c) that
det(N, e, v) > 0 for the outward normal e of each face of the cylinder and the drawn tangent v at a boundary
point, where N is the outward normal of the face in the boundary circle (the boundary of a face as a surface).
"""

import math

import numpy as np

from g4kit import Scene, grid
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


def rot(w):
    return np.array([-w[1], w[0]])


def check_2d(p, n, v, inside):
    assert abs(np.linalg.det(np.array([n, v])) - 1) < 1e-12
    assert inside(p + 0.1 * rot(v)) and not inside(p + 0.1 * n)


DISC_T = [0.4, 2.0, 3.6, 5.2]
for t in DISC_T:
    p = np.array([math.cos(t), math.sin(t)])
    check_2d(p, p, rot(p), lambda q: q @ q <= 1)
ANN = lambda q: 0.25 <= q @ q <= 1
po = np.array([math.cos(0.6), math.sin(0.6)])
check_2d(po, po, rot(po), ANN)
pi_ = 0.5 * np.array([math.cos(3.6), math.sin(3.6)])
ni = -pi_ / 0.5
check_2d(pi_, ni, rot(ni), ANN)
# The solid cylinder: on the top face (normal e3) at (1, 0, H) the face boundary runs along v = e2, and the outward
# vector of the face at its edge is e1, so det(e3, e1, e2) > 0. On the bottom (normal -e3) v = -e2. On the side at
# (1, 0, H) the face normal is e1, the outward vector of the side at its top edge is e3, and v = -e2.
H = 1.2
E1, E2, E3 = np.eye(3)
assert np.linalg.det(np.array([E3, E1, E2])) > 0
assert np.linalg.det(np.array([-E3, E1, -E2])) > 0
assert np.linalg.det(np.array([E1, E3, -E2])) > 0
CYL = grid(lambda t, z: np.array([math.cos(t), math.sin(t), z]), 0, 2 * math.pi, 0, H, 36, 3)
ALT = ("Three panels. On the left, a disc whose edge runs counterclockwise, with an outward arrow and a tangent "
       "arrow at four points. In the middle, a ring whose outer edge runs counterclockwise and inner edge "
       "clockwise. On the right, a solid cylinder with arrows on its top and bottom circles and a small circular "
       "arrow on its side.")


def circle_arrows(ax, c, r, ts, sense, col="ink"):
    ax.path([(c[0] + r * math.cos(t), c[1] + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 120)],
            color=col, width=0.9)
    for t0 in ts:
        ax.path([(c[0] + r * math.cos(t), c[1] + r * math.sin(t)) for t in np.linspace(t0, t0 + sense * 0.4, 10)],
                color=col, width=0.9, arrow="->")


def nv(ax, p, n, v, s=0.4):
    ax.arrow(tuple(p), tuple(p + s * n), color="series1", width=0.9)
    ax.arrow(tuple(p), tuple(p + s * v), color="series2", width=0.9)


@figure("g4-stk-boundary", size=(FULL, 2.1), panels=3, ratios=(1, 1, 1), view=(-60, 25), share=False, alt=ALT)
def boundary(a, b, c):
    a.view(-1.5, 1.5, -1.5, 1.5)
    a.region([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 120)], color="series1")
    circle_arrows(a, (0, 0), 1.0, [1.1, 2.7, 4.3, 5.9], 1)
    for t in DISC_T:
        p = np.array([math.cos(t), math.sin(t)])
        nv(a, p, p, rot(p))
    p = np.array([math.cos(0.4), math.sin(0.4)])
    a.label(tuple(p + 0.4 * p), "N", pos="right", gap=2.0, size="footnotesize", color="series1")
    a.label(tuple(p + 0.4 * rot(p)), "v", pos="above", gap=2.0, size="footnotesize", color="series2")
    b.view(-1.5, 1.5, -1.5, 1.5)
    outer = [(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 120)]
    inner = [(0.5 * math.cos(t), 0.5 * math.sin(t)) for t in np.linspace(2 * math.pi, 0, 80)]
    b.path(outer + inner, color=None, closed=True, fill="series1!15")
    circle_arrows(b, (0, 0), 1.0, [1.6, 3.7, 5.3], 1)
    circle_arrows(b, (0, 0), 0.5, [1.2, 5.0], -1)
    nv(b, po, po, rot(po))
    nv(b, pi_, ni, rot(ni), s=0.3)
    s = Scene(c)
    s.surface(CYL, color="muted", edge="muted", width=0.05, k=(0.6, 0.9), opacity=0.7)
    # The solid cylinder has a top face; the bottom face is hidden.
    s.items.append((s.depth((0, 0, H)), "face", (CYL[:-1, -1], tint("muted", 0.8), "muted", 0.05, None)))
    # Nothing hides the top circle, so it is drawn after the top face.
    for z, sense, col, up in ((H, 1, "series1", 1.0), (0.0, -1, "series2", 0.0)):
        s.curve([np.array([math.cos(t), math.sin(t), z]) for t in np.linspace(0, 2 * math.pi, 72)],
                color="ink", width=0.6, bias=0.03 + up)
        for t0 in (0.3, 2.4, 4.4):
            pts = [np.array([math.cos(t), math.sin(t), z]) for t in np.linspace(t0, t0 + sense * 0.5, 8)]
            s.curve(pts[:-1], color=col, width=1.0, bias=0.1 + up)
            s.arrow(pts[-2], pts[-1], bias=0.12 + up, color=col, width=1.0)
    t0, z0 = -0.9, 0.6
    cc = np.array([math.cos(t0), math.sin(t0), z0])
    ea, eb = np.array([-math.sin(t0), math.cos(t0), 0.0]), E3
    assert np.linalg.det(np.array([cc - np.array([0, 0, z0]), ea, eb])) > 0
    ring = [cc + 0.22 * (math.cos(u) * ea + math.sin(u) * eb) for u in np.linspace(0.3, 1.85 * math.pi, 30)]
    s.curve(ring[:-3], color="series1", width=0.9, bias=0.15)
    s.arrow(ring[-4], ring[-1], bias=0.17, color="series1", width=0.9)
    s.draw()
