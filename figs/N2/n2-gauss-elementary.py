"""N2, Chapter 15, fig:sg-gauss-elementary.

The solid E between the graphs of phi(x, y) = 0.45 + 0.15 x and psi(x, y) = 1.35 + 0.25 (1 - x^2 - y^2) over the
unit disc D of the plane z = 0. The outward normal is drawn at three points, at length 0.45: on the top at (0, 0,
psi), where it is (0, 0, 1); on the side wall at the angle theta = -0.35, halfway up, where it is (cos theta, sin
theta, 0); and on the bottom at (-0.2, -0.5, phi), where it is (phi_x, 0, -1)/|(phi_x, 0, -1)|. A vertical segment
at (0.35, -0.3) rises from D, enters E through the bottom and leaves it through the top.

The method: the program draws D, the hidden parts (the bottom normal, the inside of the segment) and then the front
half of the side wall and the top as cells from back to front; the side wall is a little transparent. The visible
normals, the rims and the outer part of the segment come last. It checks that phi < psi on D, that the normals point
out of E (a small step along each one leaves E), and that the front half of the wall faces the eye.
"""

import math

import numpy as np

from mhb.figlib import figure, tint

VIEW = (-62, 32)
LEN = 0.45


def phi(x, y):
    return 0.45 + 0.15 * x


def psi(x, y):
    return 1.35 + 0.25 * (1 - x * x - y * y)


def inside(p):
    return p[0] ** 2 + p[1] ** 2 <= 1 and phi(p[0], p[1]) <= p[2] <= psi(p[0], p[1])


TH = -0.35
TOP = np.array([0.0, 0.0, psi(0, 0)])
SX, SY = math.cos(TH), math.sin(TH)
SIDE = np.array([SX, SY, (phi(SX, SY) + psi(SX, SY)) / 2])
BOT = np.array([-0.2, -0.5, phi(-0.2, -0.5)])
N_TOP = np.array([0.0, 0.0, 1.0])
N_SIDE = np.array([math.cos(TH), math.sin(TH), 0.0])
N_BOT = np.array([0.15, 0.0, -1.0]) / math.hypot(0.15, 1.0)
for x in np.linspace(-1, 1, 21):
    for y in np.linspace(-1, 1, 21):
        if x * x + y * y <= 1:
            assert phi(x, y) < psi(x, y)
for p, n in ((TOP, N_TOP), (SIDE, N_SIDE), (BOT, N_BOT)):
    assert not inside(p + 1e-3 * n) and inside(p - 1e-3 * n)
SEG = (0.35, -0.3)
ALT = ("A solid drawn in space above a flat disc: its top is a low dome and its bottom a tilted plane, joined by a "
       "vertical side wall. Arrows point out of the solid: up from the top, sideways from the wall, and down from "
       "the bottom, dimmed behind the wall. A vertical line rises from the disc and passes through the solid.")


@figure("n2-gauss-elementary", size=(3.4, 2.7), view=VIEW, alt=ALT)
def elementary(c):
    cam = c.camera
    light = cam.eye + 0.6 * cam.up - 0.4 * cam.right
    light /= np.linalg.norm(light)
    t = np.linspace(0, 2 * math.pi, 97)
    c.path([(math.cos(a), math.sin(a), 0) for a in t], color=tint("accent", 0.45), width=0.5, closed=True,
           fill=tint("accent", 0.9))
    x, y = SEG
    c.path([(x, y, 0), (x, y, phi(x, y))], color="ink", width=0.8)
    c.path([(x, y, phi(x, y)), (x, y, psi(x, y))], color="ink", width=0.7, dash="dashed")
    c.path([BOT, BOT + LEN * N_BOT], color="accent", width=1.0, arrow="->")
    items = []
    n = 48
    for i in range(n):
        a0, a1 = t[2 * i], t[2 * i + 2]
        nn = np.array([math.cos((a0 + a1) / 2), math.sin((a0 + a1) / 2), 0.0])
        if nn @ cam.eye <= 0:
            continue
        pts = []
        for a, top in ((a0, False), (a1, False), (a1, True), (a0, True)):
            px, py = math.cos(a), math.sin(a)
            pts.append(np.array([px, py, psi(px, py) if top else phi(px, py)]))
        k = 0.6 + 0.3 * max(0.0, float(nn @ light))
        items.append((float(cam.depth(np.mean(pts, axis=0))), pts, k, 0.82))
    for i in range(8):
        for j in range(n):
            s0, s1 = i / 8, (i + 1) / 8
            a0, a1 = t[2 * j], t[2 * j + 2]
            pts = [np.array([s * math.cos(a), s * math.sin(a), psi(s * math.cos(a), s * math.sin(a))])
                   for s, a in ((s0, a0), (s1, a0), (s1, a1), (s0, a1))]
            m = np.mean(pts, axis=0)
            nn = np.array([0.5 * m[0], 0.5 * m[1], 1.0])
            nn /= np.linalg.norm(nn)
            assert nn @ cam.eye > 0
            k = 0.62 + 0.3 * max(0.0, float(nn @ light))
            items.append((float(cam.depth(m)) + 5, pts, k, 1.0))
    items.sort(key=lambda it: it[0])
    for _, pts, k, op in items:
        c.path(cam.project(np.array(pts)), color=tint("accent", k - 0.04), width=0.1, closed=True,
               fill=tint("accent", k), opacity=op)
    c.path([(math.cos(a), math.sin(a), psi(math.cos(a), math.sin(a))) for a in t], color="ink", width=0.9)
    ae = math.atan2(cam.eye[1], cam.eye[0])
    front = np.linspace(ae - math.pi / 2, ae + math.pi / 2, 49)
    c.path([(math.cos(a), math.sin(a), phi(math.cos(a), math.sin(a))) for a in front], color="ink", width=0.9)
    for p, nv in ((TOP, N_TOP), (SIDE, N_SIDE)):
        c.path([p, p + LEN * nv], color="accent", width=1.0, arrow="->")
    c.path([(x, y, psi(x, y)), (x, y, psi(x, y) + 0.4)], color="ink", width=0.8, arrow="->")
    c.label((0.75, -0.95, 0), "D", pos="below right")
    c.label((-1, 0.2, psi(-1, 0.2)), r"\psi", pos="above left")
    c.label((-1, 0.3, phi(-1, 0.3)), r"\varphi", pos="left")
