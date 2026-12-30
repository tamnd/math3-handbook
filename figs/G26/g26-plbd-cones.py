"""G26, Chapter 10, fig:plbd-cones. The cones in the proof of thm:plbd-unconditional in the plane.

K_+ is the positive quarter of an unconditional polygon K, given by its vertices in the quarter. F_1 is the face of
K_+ on the axis x_1 = 0 (length a_1) and F_2 the face on x_2 = 0 (length a_2). For a point x of K_+ the cones
C_i = conv({x} and F_i) are triangles of the areas x_i a_i / 2, and they meet only on the segment [0, x]. The point y
with y_i = a_i / (2 vol(K_+)) lies in the quarter of the polar, which is the set of y >= 0 with <v, y> <= 1 for the
vertices v of K_+. The program checks these facts and the same facts for the polar and the point y.
"""

import numpy as np

from mhb.figlib import FULL, figure

KP = np.array([(0.0, 0.0), (1.5, 0.0), (1.35, 0.7), (0.8, 1.1), (0.0, 1.25)])


def area(p):
    x, y = p[:, 0], p[:, 1]
    return 0.5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))


def quarter_polar(p):
    """Vertices of {y >= 0 : <v, y> <= 1 for the vertices v of p} for a quarter polygon p listed from (0,0)
    counterclockwise: the corner 0, the points on the axes and the intersections of consecutive edge lines."""
    vs = [v for v in p if np.linalg.norm(v) > 0]
    pts = [np.zeros(2), np.array([1 / max(v[0] for v in vs), 0.0])]
    # the polar boundary has one edge <v, y> = 1 for each vertex v that is not on an axis or that is extreme
    for v, w in zip(vs, vs[1:]):
        pts.append(np.linalg.solve(np.array([v, w]), np.ones(2)))
    pts.append(np.array([0.0, 1 / max(v[1] for v in vs)]))
    out = []
    for q in pts:
        if all(np.dot(q, v) <= 1 + 1e-12 for v in vs) and not any(np.allclose(q, r) for r in out):
            out.append(q)
    return np.array(out)


QP = quarter_polar(KP)
assert area(KP) > 0 and area(QP) > 0
for q in QP:
    assert np.all(KP @ q <= 1 + 1e-12)

V = area(KP)
A1, A2 = KP[4][1], KP[1][0]          # lengths of the faces on the axes x_1 = 0 and x_2 = 0
X = np.array([0.75, 0.6])
assert np.all(KP @ np.zeros(2) <= 1)
C1 = np.array([X, (0.0, A1), (0.0, 0.0)])          # cone over F_1 (on the x_2 axis)
C2 = np.array([X, (0.0, 0.0), (A2, 0.0)])          # cone over F_2 (on the x_1 axis)
assert np.allclose([abs(area(C1)), abs(area(C2))], [X[0] * A1 / 2, X[1] * A2 / 2])
assert abs(area(C1)) + abs(area(C2)) <= V
Y = np.array([A1, A2]) / (2 * V)
assert np.all(KP @ Y <= 1 + 1e-12)                  # y is in the quarter of the polar
B1, B2 = QP[-1][1], QP[1][0]
D1 = np.array([Y, (0.0, B1), (0.0, 0.0)])
D2 = np.array([Y, (0.0, 0.0), (B2, 0.0)])
assert abs(area(D1)) + abs(area(D2)) <= area(QP) + 1e-12
assert V * area(QP) >= 0.5                          # the claim vol(K_+) vol(K°_+) >= 1/2!
print(f"V = {V:.4f}  y = {Y.round(4)}  polar quarter area = {area(QP):.4f}  product = {V * area(QP):.4f}")

ALT = ("Two quarter planes. Left: a convex region in the positive quarter with sides on both axes, a point x inside "
       "it and two shaded triangles from x to the two sides on the axes; they meet only along the segment from the "
       "origin to x. Right: the quarter of the polar, a point y inside it and its two triangles in the same way.")


def panel(c, P, p, d1, d2, name, pname, at, apos, ppos, pgap):
    c.segment((0, 0), (1.05 * max(P[:, 0]) + 0.15, 0), color="muted", width=0.4)
    c.segment((0, 0), (0, 1.05 * max(P[:, 1]) + 0.15), color="muted", width=0.4)
    c.region(d1, color="accent", k=0.35)
    c.region(d2, color="accent", k=0.18)
    c.polygon(d1, color="accent", width=0.5)
    c.polygon(d2, color="accent", width=0.5)
    c.polygon(P, color="ink", width=0.9)
    c.point(p, pname, pos=ppos, gap=pgap, halo=True)
    c.label(at, name, pos=apos, gap=2)


@figure("g26-plbd-cones", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def cones(a, b):
    panel(a, KP, X, C1, C2, "K_+", "x", (1.0, 0.75), "center", "above right", 3)
    panel(b, QP, Y, D1, D2, r"K^\circ_+", "y", (QP[1][0] + 0.02, 0.15), "right", "below", 8)
