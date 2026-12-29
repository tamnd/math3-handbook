"""G26, Chapter 10, fig:plbd-shadow. A pentagon with a moving vertex (ex:plbd-pentagon).

P is the regular pentagon with the vertices at the angles pi/2 + 2 pi k/5 on the unit circle, v = (0, 1), and a and
b are the vertices after and before v in the order of the figure, with b - a horizontal. P_t has the vertex
v_t = v + t(b - a). For t in J = (-0.618034, 0.618034) it is a convex pentagon of the same area; at the ends v_t is
on the line of an edge and P_t is a quadrilateral. The program computes the area of the polar of P_t as the area of
the polygon of the solutions of <p_k, y> = 1 = <p_{k+1}, y>, checks the table of the example, the formula
eq:plbd-vertex at t = 0.1, and the concavity of the curve.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

ANG = math.pi / 2 + 2 * math.pi * np.arange(5) / 5
P = np.column_stack([np.cos(ANG), np.sin(ANG)])        # P[0] = v, P[1] = b (left), P[4] = a (right)
V, B, A = P[0], P[1], P[4]
D = B - A


def area(p):
    x, y = p[:, 0], p[:, 1]
    return 0.5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))


def polar_area(p):
    q = [np.linalg.solve(np.array([p[k], p[(k + 1) % len(p)]]), np.ones(2)) for k in range(len(p))]
    return area(np.array(q))


def pt(t):
    q = P.copy()
    q[0] = V + t * D
    return q


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


# J: v_t on the line through a and its other neighbour P[3], or through b and P[2]
s = det(A - P[3], V - A) / -det(A - P[3], D)
TE = abs(s)
assert np.allclose(det(A - P[3], V + TE * D - A), 0) or np.allclose(det(A - P[3], V - TE * D - A), 0)
assert abs(TE - 0.618034) < 1e-6
for t in np.linspace(-TE, TE, 9):
    assert np.allclose(area(pt(t)), area(P))
TAB = {-0.618034: 3.355198, -0.309017: 3.571213, 0.0: 3.632713, 0.309017: 3.571213, 0.618034: 3.355198}
for t, val in TAB.items():
    tt = TE * np.sign(t) if abs(abs(t) - TE) < 1e-6 else t
    assert abs(polar_area(pt(tt)) - val) < 2e-6, (t, polar_area(pt(tt)))
# eq:plbd-vertex at t = 0.1, with P' the quadrilateral without v
PQ = np.array([P[1], P[2], P[3], P[4]])
DELTA = abs(det(V - A, B - A)) / 2
vt = V + 0.1 * D
form = polar_area(PQ) - 2 * DELTA ** 2 / (det(A, B) * det(vt, B) * det(A, vt))
assert abs(form - polar_area(pt(0.1))) < 1e-9 and abs(form - 3.626483) < 2e-6
TS = np.linspace(-TE, TE, 121)
AR = np.array([polar_area(pt(t)) for t in TS])
assert np.all(np.diff(AR, 2) < 0)                      # concave
assert np.argmax(AR) == 60
print(f"J half-length {TE:.6f}  max {AR.max():.6f}  ends {AR[0]:.6f}")

Y0, SY = 3.3, 2.0          # panel (b) draws the area A at the height SY * (A - Y0)
ALT = ("Left: a regular pentagon with its top corner v; the corner can slide along a horizontal line, and two dashed "
       "outlines show the end positions, where the corner lies on the line of a side and the pentagon becomes a "
       "four-sided figure. Right: a graph of the area of the polar against t, a concave arch that is highest at t = 0.")


@figure("g26-plbd-shadow", size=(FULL, 2.4), panels=2, share=False, ratios=(1.0, 1.1), alt=ALT)
def shadow(a, b):
    a.segment(V - 1.25 * TE * D, V + 1.25 * TE * D, color="muted", width=0.4)
    for t in (-TE, TE):
        a.polygon(pt(t), color="muted", dash="dashed", width=0.6)
    a.region(P, color="accent")
    a.polygon(P, color="ink", width=0.9)
    a.point(V, "v", pos="above", gap=3)
    a.point(A, "a", pos="right", gap=3)
    a.point(B, "b", pos="left", gap=3)
    a.arrow(V + np.array([-0.14, 0.16]), V + np.array([-0.57, 0.16]), width=0.5)
    a.point((0, 0), r=1.1)

    b.axes(-0.75, 0.75, 0, SY * 0.4, xlabel="t", ylabel=r"\operatorname{vol}(P_t^\circ)",
           xticks=[-0.6, -0.3, 0, 0.3, 0.6], yticks=[SY * k for k in (0.0, 0.1, 0.2, 0.3)],
           yticklabels=["3.3", "3.4", "3.5", "3.6"], origin=(-0.75, 0), zero="3.3")
    b.curve(np.column_stack([TS, SY * (AR - Y0)]))
    b.point((0, SY * (AR.max() - Y0)), r=1.5, color="accent")
