"""N10, Chapter 2, fig:hgr-linear-types. Orbits of six planar linear maps.

One or two orbits per panel are drawn as dots joined by arrows (arrows shorter than 0.1 are left out), with the
dashed invariant curves through their first points (and, for the two reflections, the mirror images of these
curves, which the orbits visit on alternate steps).

The maps are diag(0.8, 0.5) (a sink), diag(1.25, 2) (a source), diag(0.6, 1.5) (a saddle), diag(-0.8, 0.5) (a sink
with a reflection), diag(0.6, -1.5) (a saddle with a reflection) and 0.9 times the rotation by pi/6 (a spiral sink).
For a diagonal map diag(l1, l2) the orbit of (a, b) lies on the curve t -> (|l1|^t a, |l2|^t b) and its mirror
images, which is the curve |y| = C |x|^gamma of eq:hgr-invariant-curves with gamma = log|l2| / log|l1|. The program
checks the type of each map from its eigenvalues, and checks that the marked points A^k z lie on these curves.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

W = 1.2
ROT = 0.9 * np.array([[math.cos(math.pi / 6), -math.sin(math.pi / 6)], [math.sin(math.pi / 6), math.cos(math.pi / 6)]])
MAPS = [("sink", np.diag([0.8, 0.5])), ("source", np.diag([1.25, 2.0])), ("saddle", np.diag([0.6, 1.5])),
        ("sink", np.diag([-0.8, 0.5])), ("saddle", np.diag([0.6, -1.5])), ("sink", ROT)]
# the orbits drawn with arrows: (map index, start, number of steps)
ORBITS = [(0, [(0.55, 0.95), (-1.1, -0.4)], 12), (1, [(0.04, 0.02), (-0.045, -0.006)], 14),
          (2, [(1.15, 0.05), (-1.15, -0.08)], 9), (3, [(0.55, 0.95)], 10),
          (4, [(1.15, 0.12)], 9), (5, [(1.15, 0.0)], 24)]


def kind(A):
    m = sorted(abs(np.linalg.eigvals(A)))
    if m[1] < 1:
        return "sink"
    if m[0] > 1:
        return "source"
    return "saddle" if m[0] < 1 < m[1] else "none"


def inside(p, w=W):
    return abs(p[0]) <= w and abs(p[1]) <= w


def orbit(A, z, ks=range(-14, 15)):
    out = []
    for k in ks:
        p = np.linalg.matrix_power(A, k) @ np.array(z) if k >= 0 else np.linalg.matrix_power(np.linalg.inv(A), -k) @ z
        if inside(p):
            out.append(tuple(p))
    return out


def curve(A, z):
    """The continuous curve through z on which the orbit lies (for a diagonal map, up to the signs)."""
    pts = []
    for i in range(-140, 141):
        t = i / 10
        if A is ROT:
            p = 0.9 ** t * np.array([[math.cos(t * math.pi / 6), -math.sin(t * math.pi / 6)],
                                     [math.sin(t * math.pi / 6), math.cos(t * math.pi / 6)]]) @ np.array(z)
        else:
            p = np.array([abs(A[0, 0]) ** t * z[0], abs(A[1, 1]) ** t * z[1]])
        if inside(p):
            pts.append(tuple(p))
    return pts


for name, A in MAPS:
    assert kind(A) == name
for name, A in MAPS[:5]:
    g = math.log(abs(A[1, 1])) / math.log(abs(A[0, 0]))
    for z in ORBITS[[m[1] is A for m in MAPS].index(True)][1]:
        C = abs(z[1]) / abs(z[0]) ** g
        for p in orbit(A, z):
            assert abs(abs(p[1]) - C * abs(p[0]) ** g) < 1e-9 * max(1, abs(p[1]))



def steps(A, z, n):
    pts = [np.array(z, dtype=float)]
    for _ in range(n):
        pts.append(A @ pts[-1])
    return [tuple(p) for p in pts]


for i, zs, n in ORBITS:
    for z in zs:
        P = steps(MAPS[i][1], z, n)
        assert inside(P[0]) and sum(inside(p) for p in P) >= 6

ALT = ("Six square panels in two rows, each with the coordinate axes, dashed curves, and one or two orbits drawn as "
       "accent dots joined by arrows. (a) Two half parabolas that are flat at the origin, one going up on the right "
       "and one going down on the left, and the arrows run along them into the origin. (b) Two half curves of the "
       "same kind, but much steeper and closer to the vertical axis, with the arrows running out. (c) Hyperbolas "
       "round the axes; the arrows come in along the horizontal axis and leave along the vertical one. (d) "
       "Parabolas, with the arrows hopping between the left and right halves while they run in. (e) Hyperbolas, with "
       "the arrows hopping between the upper and lower halves while they run out. (f) A spiral winding into the "
       "origin.")

TITLES = ["sink", "source", "saddle", "sink with reflection", "saddle with reflection", "spiral sink"]


@figure("n10-hgr-linear-types", size=(FULL, 3.6), panels=6, cols=3, alt=ALT)
def linear_types(*cs):
    for c, (name, A), title in zip(cs, MAPS, TITLES):
        c.view(-W, W, -W, W)
        c.segment((-W, 0), (W, 0), color="muted", width=style.AXIS)
        c.segment((0, -W), (0, W), color="muted", width=style.AXIS)
        if A is ROT:
            c.path(curve(A, (1.15, 0.0)), color="muted", width=style.CTRL, dash="dashed")
        j = [m[1] is A for m in MAPS].index(True)
        for z in ORBITS[j][1]:
            P = steps(A, z, ORBITS[j][2])
            if A is not ROT:
                cur = curve(A, z)
                for sx, sy in {(1, 1), (int(np.sign(A[0, 0])), int(np.sign(A[1, 1])))}:
                    c.path([(sx * x, sy * y) for x, y in cur], color="muted", width=style.CTRL, dash="dashed")
            for p, q in zip(P, P[1:]):
                if inside(p) and inside(q) and math.dist(p, q) > 0.1:
                    c.arrow(p, q, color="accent", width=style.AXIS)
            for p in P:
                if inside(p):
                    c.point(p, r=1.1, color="accent")
        c.point((0, 0), r=1.3)
        c.caption = title
