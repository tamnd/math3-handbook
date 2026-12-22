"""G7, Chapter 9, fig:blw-quadric. The projection of the quadric x^2 + y^2 = z^2 + 1 from a point o to a plane.

The point is o = (-1, 0, 0), and the plane is z = -C. The two lines of the quadric through o are (-1, s, s) and (-1, -s, s). They
meet the plane in p_2 and p_3. The program checks this, and that the line of o and a point q of the quadric meets the plane
in the marked point.
"""

import numpy as np

from mhb.figlib import figure, style, tint

H, C, N = 0.95, 1.75, 36
O = np.array([-1.0, 0, 0])
on = lambda p: abs(p[0]**2 + p[1]**2 - p[2]**2 - 1) < 1e-12
for s in np.linspace(-H, H, 9):
    assert on((-1, s, s)) and on((-1, -s, s))
P2, P3 = np.array([-1, -C, -C]), np.array([-1, C, -C])
assert on(P2) and on(P3)


def pt(a, z):
    r = np.hypot(1, z)
    return np.array([r * np.cos(a), r * np.sin(a), z])


Q = pt(np.radians(-82), -0.72)
assert on(Q)
u = -C / Q[2]
Q1 = O + u * (Q - O)
assert abs(Q1[2] + C) < 1e-12

ALT = ("A surface with the shape of a cooling tower above a plane. Two thick straight lines on the surface cross at the point o. "
       "They go on, dashed, to the points p_2 and p_3 of the plane, and the line through these points is thick. A third dashed line goes "
       "from o through a point q of the surface to a point of the plane.")


@figure("g7-blw-quadric", size=(4.6, 3.1), view=(-128, 20), alt=ALT)
def quadric(cv):
    x0, x1, y0, y1 = -1.7, 2.9, -3.4, 2.4
    cv.path([(x0, y0, -C), (x1, y0, -C), (x1, y1, -C), (x0, y1, -C)], color="muted", fill=tint("muted", 0.88), closed=True,
            width=style.CTRL)
    cv.path([(-1, y0, -C), (-1, y1, -C)], color="series2", width=1.6)
    for y, col in ((1, "series3"), (-1, "series4")):
        cv.path([(-1, -y * H, -H), (-1, -y * C, -C)], color=col, width=0.8, dash="dashed")
    cv.path([Q, Q1], color="ink", width=0.6, dash="dashed")
    # The surface, from the back to the front.
    A, Z = np.linspace(0, 2 * np.pi, N + 1), np.linspace(-H, H, 13)
    face = lambda i, j: [pt(A[i], Z[j]), pt(A[i + 1], Z[j]), pt(A[i + 1], Z[j + 1]), pt(A[i], Z[j + 1])]
    faces = [face(i, j) for i in range(N) for j in range(len(Z) - 1)]
    for f in sorted(faces, key=lambda f: np.mean(f, axis=0) @ cv.camera.eye):
        cv.path(f, color=None, fill=tint("series1", 0.8), opacity=0.7, closed=True)
    for z in (-H, H):
        cv.path([pt(a, z) for a in A], color="series1", width=style.VECTOR)
    for y, col in ((1, "series3"), (-1, "series4")):
        cv.path([(-1, -y * H, -H), (-1, y * H, H)], color=col, width=1.6)
    cv.path([O, Q], color="ink", width=0.6, dash="dashed")
    cv.point(O, "o", pos="above", gap=5)
    cv.point(Q, "q", pos="above")
    cv.point(Q1, color="ink")
    cv.point(P2, "p_2", pos="below", color="series3")
    cv.point(P3, "p_3", pos="below", color="series4")
