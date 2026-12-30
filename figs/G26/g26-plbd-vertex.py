"""G26, Chapter 10, fig:plbd-vertex. The moving vertex of lem:plbd-vertex for a regular pentagon.

P is the regular pentagon with the vertices at the angles pi/2 + 2 pi k/5 on the unit circle, listed
counterclockwise from v = (0, 1). Then a = P[4], v = P[0], b = P[1] are three consecutive vertices, a' = P[3] and
b' = P[2]. P_t has the vertex v_t = v + t(b - a) in the place of v, and J = (t_-, t_+) with t_+ = -t_- = 0.618034.
At t_- the point v_t is on the line through a' and a, at t_+ on the line through b and b'. Left: P, the line of the
v_t, the two end positions and v_t for t = 0.3. Right: the polar of P' (the quadrilateral without v), the polar of
P_t for t = 0.3, and the triangle that the line <y, v_t> = 1 cuts off. The program checks the facts of the text:
the area of P_t is constant, eq:plbd-vertex holds, the area of the polar is concave on J, and the cut triangle has
the area vol(P'°) - vol(P_t°).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

ANG = math.pi / 2 + 2 * math.pi * np.arange(5) / 5
P = np.column_stack([np.cos(ANG), np.sin(ANG)])
V, B, B2, A2, A = P[0], P[1], P[2], P[3], P[4]
D = B - A
T0 = 0.3


def area(p):
    x, y = p[:, 0], p[:, 1]
    return 0.5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))


def polar(p):
    """The polar of a polygon with 0 inside, vertices counterclockwise: one vertex for each edge."""
    return np.array([np.linalg.solve(np.array([p[k], p[(k + 1) % len(p)]]), np.ones(2)) for k in range(len(p))])


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def pt(t):
    q = P.copy()
    q[0] = V + t * D
    return q


assert area(P) > 0 and det(A, B) > 0
TE = det(A - A2, V - A) / det(A - A2, D)            # det(a - a', v_t - a) = 0 at t = -TE
assert abs(TE - 0.618034) < 1e-6
assert np.allclose(det(A - A2, V - TE * D - A), 0) and np.allclose(det(B - (V + TE * D), B2 - B), 0)
for t in np.linspace(-TE, TE, 9):
    assert np.allclose(area(pt(t)), area(P))
PQ = np.array([B, B2, A2, A])                          # P', counterclockwise
DELTA = abs(det(V - A, B - A)) / 2
for t in (-0.4, 0.1, T0):
    vt = V + t * D
    form = area(polar(PQ)) - 2 * DELTA ** 2 / (det(A, B) * det(vt, B) * det(A, vt))
    assert abs(form - area(polar(pt(t)))) < 1e-9
assert abs(area(polar(pt(0.1))) - 3.626483) < 2e-6 and abs(area(polar(P)) - 3.632713) < 2e-6
TS = np.linspace(-TE + 1e-6, TE - 1e-6, 81)
assert np.all(np.diff([area(polar(pt(t))) for t in TS], 2) < 0)
VT = V + T0 * D
CUT = np.array([np.linalg.solve(np.array([A, B]), np.ones(2)), np.linalg.solve(np.array([A, VT]), np.ones(2)),
                np.linalg.solve(np.array([VT, B]), np.ones(2))])
assert np.allclose(abs(area(CUT)), area(polar(PQ)) - area(polar(pt(T0))))
assert np.allclose(CUT[0], (0, 1 / A[1]))
print(f"t+ = {TE:.6f}  vol(P'°) = {area(polar(PQ)):.6f}  vol(P_t°) = {area(polar(pt(T0))):.6f}")

ALT = ("Left: a regular pentagon with the corners a, v, b, b' and a' in counterclockwise order. The top corner v can "
       "slide along the horizontal line through it to a point v_t; two dashed outlines show the end positions, where "
       "the corner lies on the line of a side. Right: the polar of the four-sided figure without v, dashed and with a "
       "high top corner, the shaded polar of the moved pentagon, and the pale triangle near the top that is cut off.")


@figure("g26-plbd-vertex", size=(FULL, 2.8), panels=2, share=False, ratios=(1.35, 1.0), alt=ALT)
def vertex(a, b):
    ends = (V - TE * D, V + TE * D)
    a.segment(ends[0] + np.array([0.2, 0]), ends[1] - np.array([0.2, 0]), color="muted", width=0.4)
    for t in (-TE, TE):
        a.polygon(pt(t), color="muted", dash="dashed", width=0.6)
    a.region(P, color="accent")
    a.polygon(P, color="ink", width=0.9)
    a.polyline([A, VT, B], color="accent", width=0.9)
    a.point(V, "v", pos="above", gap=3)
    a.point(VT, "v_t", pos="above", gap=3, color="accent")
    a.point(ends[0], "v_{t_-}", pos="above", gap=3)
    a.point(ends[1], "v_{t_+}", pos="above", gap=3)
    a.point(A, "a", pos="right", gap=3)
    a.point(B, "b", pos="left", gap=3)
    a.point(A2, "a'", pos="below right", gap=3)
    a.point(B2, "b'", pos="below left", gap=3)
    a.point((0, 0), "0", pos="below", r=1.1, gap=2.5)

    QP, QT = polar(PQ), polar(pt(T0))
    b.region(QT, color="accent")
    b.region(CUT, color="accent", k=0.95)
    b.polygon(QP, color="muted", dash="dashed", width=0.6)
    b.polygon(QT, color="ink", width=0.9)
    b.label(CUT[0], r"P'^\circ", pos="right", gap=4)
    b.label((0.0, -0.6), r"P_t^\circ", pos="center")
    b.point((0, 0), "0", pos="right", r=1.1, gap=2.5)
