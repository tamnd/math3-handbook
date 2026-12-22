"""G6, Chapter 1, fig:rsurf-opening. The surface of the square root over the unit disc, drawn in space.

The surface is the set of points (r cos t, r sin t, H sqrt(r) sin(t/2)) for 0 < r <= 1 and 0 <= t <= 4 pi, the graph of
Im sqrt z over the disc with the height scaled by H = 0.75. The sheet 0 <= t <= 2 pi, where the height is at least 0,
has the accent tint, and the sheet 2 pi <= t <= 4 pi, where it is at most 0, has a grey tint. The two sheets meet along
the cut [0, 1), drawn as a dark line. A path at radius 0.7 runs once round 0, from t = pi/2 on the first sheet to
t = 5 pi/2 on the second, above the closed loop |z| = 0.7 of the disc drawn below. The surface is cut into small
quadrilaterals drawn from back to front; a part of a curve that a nearer quadrilateral covers is dashed. The program
checks that the height is 0 at t = 0 and t = 2 pi, that t -> t + 2 pi changes its sign, that the lifted path ends on
the other sheet above its starting point, and that the two branches f(r, t) = sqrt(r) e^{it/2} and f(r, t + 2 pi) are
the two square roots of the same z.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, Camera, figure, tint

H = 0.75          # the vertical scale of the drawing
AZ, EL = 8, 15
CAM = Camera(AZ, EL)
Z0 = -1.05        # the height of the disc |z| < 1 drawn below the surface
RL = 0.7          # the radius of the loop


def height(r, t):
    return math.sqrt(r) * math.sin(t / 2)


def S(r, t):
    return np.array([r * math.cos(t), r * math.sin(t), H * height(r, t)])


for r in (0.1, 0.4, 0.9, 1.0):
    assert abs(height(r, 0)) < 1e-12 and abs(height(r, 2 * math.pi)) < 1e-12
    for t in np.linspace(0, 2 * math.pi, 13):
        assert abs(height(r, t + 2 * math.pi) + height(r, t)) < 1e-12
        w1, w2 = cmath.sqrt(r) * cmath.exp(0.5j * t), cmath.sqrt(r) * cmath.exp(0.5j * (t + 2 * math.pi))
        z = r * cmath.exp(1j * t)
        assert abs(w1 ** 2 - z) < 1e-12 and abs(w2 ** 2 - z) < 1e-12 and abs(w1 + w2) < 1e-12
        assert abs(w1.imag - height(r, t)) < 1e-12
assert np.allclose(S(RL, math.pi / 2)[:2], S(RL, 5 * math.pi / 2)[:2])
assert abs(S(RL, math.pi / 2)[2] + S(RL, 5 * math.pi / 2)[2]) < 1e-12 and S(RL, math.pi / 2)[2] > 0.3

NR, NT = 9, 56     # the quadrilaterals of one sheet: NR across, NT around
RS = np.linspace(0.0, 1.0, NR + 1) ** 1.3
LIGHT = np.array([-0.35, -0.55, 1.0]) / np.linalg.norm([-0.35, -0.55, 1.0])

ALT = ("A surface in space over a disc drawn below it. The surface is made of two sheets, one tinted in the accent "
       "colour and lying above the level of the cut, the other grey and lying below it. Both sheets rise or fall "
       "from a dark segment, the cut from 0 to the edge, where they cross each other. A curve on the surface starts "
       "on the upper sheet, turns once round the centre and ends on the lower sheet, straight below its start. "
       "Under it, on the disc, a closed circle with an arrow goes once round 0, and the cut is a thick segment "
       "from 0 to 1.")


def faces():
    out = []
    for sheet in (0, 1):
        ts = np.linspace(2 * math.pi * sheet, 2 * math.pi * (sheet + 1), NT + 1)
        for i in range(NR):
            for j in range(NT):
                q = np.array([S(RS[i], ts[j]), S(RS[i + 1], ts[j]), S(RS[i + 1], ts[j + 1]), S(RS[i], ts[j + 1])])
                out.append((q, sheet))
    return out


FACES = faces()
TRI = np.array([q[[0, 1, 2]] for q, _ in FACES] + [q[[0, 2, 3]] for q, _ in FACES])
T2, TD = CAM.project(TRI), CAM.depth(TRI)


def hidden(p, eps=0.03):
    """True when a triangle of the surface is in front of the point p."""
    q, d = CAM.project(p), CAM.depth(p)
    a, b, c = T2[:, 0], T2[:, 1], T2[:, 2]
    v0, v1, v2 = b - a, c - a, q - a
    den = v0[:, 0] * v1[:, 1] - v1[:, 0] * v0[:, 1]
    ok = np.abs(den) > 1e-12
    den = np.where(ok, den, 1.0)
    l1 = (v2[:, 0] * v1[:, 1] - v1[:, 0] * v2[:, 1]) / den
    l2 = (v0[:, 0] * v2[:, 1] - v2[:, 0] * v0[:, 1]) / den
    l0 = 1 - l1 - l2
    inside = ok & (l0 >= -1e-9) & (l1 >= -1e-9) & (l2 >= -1e-9)
    dz = l0 * TD[:, 0] + l1 * TD[:, 1] + l2 * TD[:, 2]
    return bool(np.any(inside & (dz > d + eps)))


def draw_curve(c, pts, color, width, show_hidden=True):
    """The curve, solid where it can be seen and dashed and thin where the surface covers it."""
    flags = [hidden(p) for p in pts]
    run, state = [pts[0]], flags[0]
    for p, f in zip(pts[1:], flags[1:]):
        run.append(p)
        if f != state:
            if not state or show_hidden:
                c.path(run, color=color, width=width * (0.55 if state else 1), dash="dashed" if state else "solid")
            run, state = [p], f
    if len(run) > 1 and (not state or show_hidden):
        c.path(run, color=color, width=width * (0.55 if state else 1), dash="dashed" if state else "solid")


@figure("g6-rsurf-opening", size=(FULL * 0.7, 2.75), view=(AZ, EL), alt=ALT)
def plot(c):
    # the disc below, with the cut and the closed loop
    us = np.linspace(0, 2 * math.pi, 145)
    c.path([(math.cos(u), math.sin(u), Z0) for u in us], color="muted", width=0.6)
    c.path([(0, 0, Z0), (1, 0, Z0)], color="accent", width=1.6)
    c.path([(RL * math.cos(u), RL * math.sin(u), Z0) for u in us], color="ink", width=0.7)
    c.arrow((RL * math.cos(0.5), RL * math.sin(0.5), Z0), (RL * math.cos(0.7), RL * math.sin(0.7), Z0), width=0.7)
    c.point((0, 0, Z0), "0", pos="left", r=1.5, size="footnotesize")
    c.label((1, 0, Z0), "1", pos="below", size="footnotesize")
    side = -CAM.right
    c.label((side[0], side[1], Z0), "|z| < 1", pos="left", size="footnotesize")
    # the surface, from back to front
    order = sorted(FACES, key=lambda f: float(CAM.depth(f[0].mean(axis=0))))
    for q, sheet in order:
        n = np.cross(q[2] - q[0], q[3] - q[1])
        n = n / (np.linalg.norm(n) or 1)
        k = abs(float(n @ LIGHT))
        col = tint("accent", 0.45 + 0.35 * k) if sheet == 0 else tint("muted", 0.4 + 0.4 * k)
        c.path(q, color=col, width=0.25, closed=True, fill=col, layer=1)
    # the rim, the cut and the lifted path
    draw_curve(c, [S(1.0, t) for t in np.linspace(0, 4 * math.pi, 361)], "ink", 0.6, show_hidden=False)
    draw_curve(c, [S(r, 0.0) for r in np.linspace(0, 1, 41)], "ink", 1.3)
    path = [S(RL, t) for t in np.linspace(math.pi / 2, 5 * math.pi / 2, 241)]
    draw_curve(c, path, "ink", 1.1)
    c.arrow(S(RL, 2.1 * math.pi), S(RL, 2.16 * math.pi), width=1.0)
    c.point(path[0], r=1.8)
    c.point(path[-1], r=1.8)
    c.text((0.5, 0.0, Z0), "cut", pos="right", size="footnotesize")
