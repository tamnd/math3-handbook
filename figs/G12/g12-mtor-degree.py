"""G12, Chapter 8, fig:mtor-degree.

The map q(u, t) = cos t + sin t u from S^2 x S^1 to S^3, with the two preimages (u, t) and (-u, -t) of a point x.

The program checks with quaternions that q(gT, t) = g (cos t + sin t i) g^-1 is cos t + sin t u with u = g i g^-1, that
both pairs have the image x, that no other pair of a fine grid has it, and that x lies in the span of 1, i and j.
"""

import math

import numpy as np

from _mtor import draw, loop
from _sutw import Eye
from mhb.figlib import FULL, figure


def mul(p, q):
    a, b = p[0], q[0]
    return np.concatenate([[a * b - p[1:] @ q[1:]], a * q[1:] + b * p[1:] + np.cross(p[1:], q[1:])])


def image(u, t):
    return np.concatenate([[math.cos(t)], math.sin(t) * np.asarray(u)])


AZ, TH = math.radians(78), math.radians(55)
U = np.array([math.cos(AZ), math.sin(AZ), 0.0])
g = np.array([0.5, -0.1, 0.7, 0.3])
g /= np.linalg.norm(g)
h = g * [1, -1, -1, -1]
v = mul(mul(g, np.array([0.0, 1, 0, 0])), h)
assert abs(v[0]) < 1e-12 and np.allclose(mul(mul(g, image([1, 0, 0], TH)), h), image(v[1:], TH))
X = image(U, TH)
assert np.allclose(X, image(-U, -TH)) and abs(X[3]) < 1e-12
for t in np.linspace(-math.pi, math.pi, 361)[1:]:
    # q(w, t) = x needs cos t = cos TH, and then w = x_v / sin t
    if abs(math.cos(t) - math.cos(TH)) < 1e-9:
        w = X[1:] / math.sin(t)
        assert np.allclose(w, U) and abs(t - TH) < 1e-6 or np.allclose(w, -U) and abs(t + TH) < 1e-6
ALT = ("Left: a sphere with a point u and the opposite point. Middle: a circle with the angles theta and minus theta. "
       "Right: a sphere with the poles 1 and minus 1 and a great circle through the poles, u and a point x.")


@figure("g12-mtor-degree", size=(FULL, 2.1), panels=3, alt=ALT)
def picture(a, b, c):
    eye = Eye()
    zero, ex, ey, ez = np.zeros(3), *np.eye(3)
    for s in (a, c):
        s.circle((0, 0), 1, color="ink", width=0.8)
        draw(s, eye, loop(zero, ex, ey))
    u = eye.page(U)
    a.path([(0, 0), u], color="accent", width=1.0, arrow="->")
    a.path([(0, 0), -u], color="ink", width=0.8, arrow="->")
    a.label(u, "u", pos="above", gap=4, color="accent")
    a.label(-u, "-u", pos="above", gap=4)
    b.circle((0, 0), 1, color="ink", width=0.8)
    p, m = np.array([math.cos(TH), math.sin(TH)]), np.array([math.cos(TH), -math.sin(TH)])
    b.path([(0, 0), (1, 0)], color="muted", width=0.5)
    b.path([(0, 0), p], color="accent", width=1.0)
    b.path([(0, 0), m], color="ink", width=0.8)
    b.point(p, color="accent", r=1.8)
    b.point(m, r=1.8)
    b.label(0.42 * np.array([math.cos(TH / 2), math.sin(TH / 2)]), r"\theta", pos="center", color="accent")
    b.label(0.48 * np.array([math.cos(TH / 2), -math.sin(TH / 2)]), r"-\theta", pos="center")
    # right: the axis of the poles is the real axis
    draw(c, eye, loop(zero, ez, U), color="accent", width=1.2, back=0.8)
    x = math.cos(TH) * ez + math.sin(TH) * U
    assert np.allclose([x[2], x[0], x[1]], X[:3])
    for q in (ez, -ez, U, -U):
        c.point(eye.page(q), r=1.5)
    c.point(eye.page(x), color="accent", r=2.2)
    c.label(eye.page(x), "x", pos="below left", gap=4, color="accent")
    c.label(eye.page(ez), "1", pos="above", gap=6)
    c.label(eye.page(-ez), "-1", pos="below", gap=6)
    c.label(u, "u", pos="below left", gap=4)
    a.caption, b.caption, c.caption = "$S^2$", "$S^1$", "in $S^3$"
