"""A8, Chapter 10, fig:fsi-forms. An invariant symmetric form for D_3 and an invariant alternating form for Q_8.

Left: the program builds D_3 from rho(r) and rho(s) of the chapter, checks that it has order 6, that every matrix M
satisfies M^T Q M = Q for the matrix Q of q(x, y) = x^2 - xy + y^2, and that the group permutes the six points
+-(1, 0), +-(0, 1), +-(1, 1), which lie on q = 1. The ellipse is drawn from a parametrization that it checks against
q = 1. Right: sigma(j) has determinant 1, so it keeps the oriented area u1 v2 - u2 v1 of the parallelogram of u, v.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

RR = np.array([[0, -1], [1, -1]])
SS = np.array([[0, 1], [1, 0]])
Q = np.array([[1, -0.5], [-0.5, 1]])


def key(m):
    return tuple(int(x) for x in m.ravel())


D3 = {key(np.eye(2, dtype=int)): np.eye(2, dtype=int)}
while True:
    new = dict(D3)
    for a in D3.values():
        for b in (RR, SS):
            new[key(a @ b)] = a @ b
    if len(new) == len(D3):
        break
    D3 = new
assert len(D3) == 6
for m in D3.values():
    assert np.allclose(m.T @ Q @ m, Q)
SIX = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]
SIXSET = set(SIX)
for p in SIX:
    assert p[0] ** 2 - p[0] * p[1] + p[1] ** 2 == 1
for m in D3.values():
    assert {tuple(int(x) for x in m @ np.array(p)) for p in SIX} == SIXSET
assert tuple(RR @ np.array([1, 0])) == (0, 1)


def ell(t):
    return (math.cos(t) + math.sin(t) / math.sqrt(3), math.cos(t) - math.sin(t) / math.sqrt(3))


for t in np.linspace(0, 2 * math.pi, 50):
    x, y = ell(t)
    assert abs(x * x - x * y + y * y - 1) < 1e-12
assert np.allclose(ell(math.pi / 3), (1, 0)) and np.allclose(ell(-math.pi / 3), (0, 1))

SJ = np.array([[0, 1], [-1, 0]])
U, V = np.array([1.3, 0.35]), np.array([0.35, 1.1])


def area(u, v):
    return u[0] * v[1] - u[1] * v[0]


assert round(np.linalg.det(SJ)) == 1
assert abs(area(SJ @ U, SJ @ V) - area(U, V)) < 1e-12 and area(U, V) > 0

ALT = ("Left: an ellipse x squared minus x y plus y squared = 1 through the six points plus or minus (1, 0), "
       "(0, 1) and (1, 1), joined by a hexagon; an arrow along the ellipse shows rho of r taking (1, 0) to (0, 1). "
       "Right: a parallelogram on vectors u and v, and its image under sigma of j, a quarter turn, with the same "
       "oriented area.")


@figure("a8-fsi-forms", size=(FULL, 2.6), alt=ALT)
def forms(c):
    o, s = (2.8, 0.0), 1.15

    def P(p):
        return (o[0] + s * p[0], o[1] + s * p[1])

    c.segment(P((-1.7, 0)), P((1.7, 0)), color="muted", width=0.4)
    c.segment(P((0, -1.6)), P((0, 1.6)), color="muted", width=0.4)
    ts = np.linspace(0, 2 * math.pi, 181)
    c.curve([P(ell(t)) for t in ts], color="accent", closed=True)
    c.polygon([P(p) for p in SIX], color="muted", width=0.5, dash="dashed")
    pos = {(1, 0): "below right", (1, 1): "below left", (0, 1): "above left", (-1, 0): "above left",
           (-1, -1): "below left", (0, -1): "below right"}
    for p in SIX:
        c.point(P(p), f"({p[0]}, {p[1]})", pos=pos[p], size="scriptsize")
    arc = [P(tuple(1.3 * x for x in ell(t))) for t in np.linspace(math.pi / 3 - 0.15, -math.pi / 3 + 0.15, 40)]
    c.path(arc, color="ink", width=0.6, arrow="->")
    c.label(arc[20], "\\rho(r)", pos="right", size="footnotesize", gap=5.0)
    c.label(P((-1.6, 1.4)), "D_3", pos="center", size="footnotesize")

    q, t = (8.2, 0.0), 1.15

    def T(p):
        return (q[0] + t * p[0], q[1] + t * p[1])

    for (u, v), names, col, ps in (((U, V), ("u", "v"), "accent", ("right", "left")),
                                   ((SJ @ U, SJ @ V), ("\\sigma(j)u", "\\sigma(j)v"), "muted", ("left", "right"))):
        pts = [T((0, 0)), T(u), T(u + v), T(v)]
        c.path(pts, color=None, closed=True, fill=tint(col, 0.85))
        c.arrow(T((0, 0)), T(u), color="ink", width=0.7, label=names[0], pos=ps[0])
        c.arrow(T((0, 0)), T(v), color="ink", width=0.7, label=names[1], pos=ps[1])
        c.segment(T(u), T(u + v), color="muted", width=0.4)
        c.segment(T(v), T(u + v), color="muted", width=0.4)
    c.label(T((U + V) / 2), "\\omega(u, v)", pos="center", size="scriptsize")
    c.label(T(SJ @ (U + V) / 2), "\\omega(u, v)", pos="center", size="scriptsize")
    c.arc(T((0, 0)), 0.6, 95, 185, color="ink", width=0.5, arrow="<-")
    c.label((T((0, 0))[0] + 0.6 * math.cos(math.radians(140)), 0.6 * math.sin(math.radians(140))), "\\sigma(j)",
            pos=140, size="footnotesize")
    c.point(T((0, 0)), None, r=1.2)
