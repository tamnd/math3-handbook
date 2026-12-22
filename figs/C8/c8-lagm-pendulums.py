"""C8, Chapter 2, fig:lagm-pendulums. Three pendulums and their generalized coordinates (eq:lagm-pendulum-charts).

(a) X(q) = (sin q, -cos q) for q = 0.7. (b) X1 = (sin a, -cos a) and X2 = X1 + (sin b, -cos b) for a = 0.45, b = 1.1.
(c) X(theta, phi) = (sin theta cos phi, sin theta sin phi, -cos theta), in an orthographic view. The program asserts
the lengths of the rods, that the dashed circle in (c) keeps the angle with the vertical, and that the two angles of
(b) are the angles of the rods with the downward direction.
"""

import math

import numpy as np

from mhb.figlib import figure, style

ALT = ("Three drawings. The first has one rod that hangs from a point, at the angle q from a dashed vertical line. The "
       "second has two rods, one hanging from the end of the other, each with its angle from a dashed vertical line. "
       "The third shows a rod in space. Its angle theta is measured from the vertical, and a dashed circle below shows "
       "the way of the bob when the angle phi changes.")

Q, A1, B1 = 0.7, 0.45, 1.1
TH, PH = 0.75, 1.15
AZ, EL = math.radians(-62), math.radians(20)


def u(a):
    return np.array([math.sin(a), -math.cos(a)])


def view(p):
    """The orthographic view of a point of space from the azimuth AZ and the elevation EL."""
    x, y, z = p
    return np.array([-math.sin(AZ) * x + math.cos(AZ) * y,
                     -math.sin(EL) * (math.cos(AZ) * x + math.sin(AZ) * y) + math.cos(EL) * z])


def sph(t, p):
    return np.array([math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), -math.cos(t)])


X1, X2 = u(A1), u(A1) + u(B1)
assert abs(np.linalg.norm(X2 - X1) - 1) < 1e-12
assert abs(math.acos((X2 - X1) @ (0, -1)) - B1) < 1e-12 and abs(math.acos(X1 @ (0, -1)) - A1) < 1e-12
RING = [sph(TH, p) for p in np.linspace(0, 2 * math.pi, 91)]
assert all(abs(p @ (0, 0, -1) - math.cos(TH)) < 1e-12 for p in RING)


def ceiling(c, x0, x1, y=0.0):
    c.segment((x0, y), (x1, y), color="ink", width=style.AXIS)
    for x in np.arange(x0 + 0.06, x1 + 1e-9, 0.09):
        c.segment((x, y), (x + 0.05, y + 0.07), color="muted", width=style.CONSTR)


@figure("c8-lagm-pendulums", size=(5.2, 2.2), panels=3, share=False, ratios=(1.0, 1.25, 1.25), alt=ALT)
def pendulums(a, b, c):
    a.view(-0.45, 1.0, -1.5, 0.25)
    ceiling(a, -0.35, 0.4)
    a.segment((0, 0), (0, -1.2), color="muted", width=style.CONSTR, dash="dashed")
    a.segment((0, 0), tuple(u(Q)), color="ink", width=style.VECTOR)
    a.point((0, 0), color="ink", r=1.2)
    a.point(tuple(u(Q)), color="accent", r=3.0)
    a.angle((0, 0), (0, -1), tuple(u(Q)), "q", r=20)
    a.label(tuple(0.6 * u(Q)), r"\ell", pos="above right", gap=2)

    b.view(-0.45, 1.7, -1.95, 0.25)
    ceiling(b, -0.35, 0.4)
    b.segment((0, 0), (0, -1.1), color="muted", width=style.CONSTR, dash="dashed")
    b.segment(tuple(X1), tuple(X1 + (0, -0.95)), color="muted", width=style.CONSTR, dash="dashed")
    b.segment((0, 0), tuple(X1), color="ink", width=style.VECTOR)
    b.segment(tuple(X1), tuple(X2), color="ink", width=style.VECTOR)
    b.angle((0, 0), (0, -1), tuple(X1), r"\theta_1", r=22)
    b.angle(tuple(X1), tuple(X1 + (0, -1)), tuple(X2), r"\theta_2", r=16)
    b.point((0, 0), color="ink", r=1.2)
    b.point(tuple(X1), r"\mathbf{X}_1", pos="above right", color="accent", r=3.0)
    b.point(tuple(X2), r"\mathbf{X}_2", pos="above", color="accent", r=3.0)

    c.view(-1.0, 1.0, -1.45, 0.35)
    o = view((0, 0, 0))
    low = view((0, 0, -math.cos(TH)))
    c.segment(tuple(view((0, 0, 0.3))), tuple(view((0, 0, -1.25))), color="muted", width=style.CONSTR, dash="dashed")
    c.path([tuple(view(p)) for p in RING], color="muted", width=style.CTRL, dash="dashed", closed=True)
    foot = view((0.95 * math.sin(TH), 0, -math.cos(TH)))
    c.segment(tuple(low), tuple(foot), color="muted", width=style.CTRL)
    x = view(sph(TH, PH))
    c.segment(tuple(low), tuple(x), color="muted", width=style.CTRL)
    c.segment(tuple(o), tuple(x), color="ink", width=style.VECTOR)
    arc = [tuple(view(0.52 * sph(t, PH))) for t in np.linspace(0, TH, 25)]
    c.path(arc, color="ink", width=style.CTRL)
    c.label(tuple(view(0.27 * sph(0.4 * TH, PH))), r"\theta", pos="below", gap=0)
    turn = [tuple(view((0.3 * math.cos(p), 0.3 * math.sin(p), -math.cos(TH)))) for p in np.linspace(0, PH, 25)]
    c.path(turn, color="ink", width=style.CTRL)
    c.label(turn[12], r"\varphi", pos="right", size="footnotesize", gap=2)
    c.point(tuple(o), color="ink", r=1.2)
    c.point(tuple(x), r"\mathbf{X}", pos="right", color="accent", r=3.0)
