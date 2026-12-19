"""N2, Chapter 10, fig:mult-tetrahedron-volume.

The tetrahedron x/a + y/b + z/c <= 1, x, y, z >= 0 with a = 2, b = 1.5, c = 1.2, cut by the plane z = 0.5. The cut is
the triangle x/a + y/b <= 1 - z/c, with area (ab/2)(1 - z/c)^2, and the volume is the integral of this area over
[0, c], which is abc/6 = 0.6.

The method: the program checks the area of the cut with the formula for a triangle, and the volume with Simpson's
rule in z and with the midpoint rule in three variables on 120^3 small boxes.
"""

import numpy as np

from mhb.figlib import figure

A, B, C, Z0 = 2.0, 1.5, 1.2, 0.5


def area(z):
    return A * B / 2 * (1 - z / C) ** 2


s = 1 - Z0 / C
tri = np.array([[0, 0], [A * s, 0], [0, B * s]])
assert abs(0.5 * abs(np.cross(np.append(tri[1], 0), np.append(tri[2], 0))[2]) - area(Z0)) < 1e-12
zz = np.linspace(0, C, 201)
w = np.ones(201)
w[1:-1:2], w[2:-1:2] = 4, 2
assert abs(C / 200 / 3 * (w * area(zz)).sum() - A * B * C / 6) < 1e-12
n = 120
m = (np.arange(n) + 0.5) / n
X, Y, Z = np.meshgrid(A * m, B * m, C * m, indexing="ij")
assert abs((X / A + Y / B + Z / C <= 1).sum() * A * B * C / n ** 3 - 0.6) < 2e-2
VIEW = (-50, 20)
ALT = ("A tetrahedron with one corner at the origin and the other three on the positive x, y and z axes at 2, 1.5 "
       "and 1.2. A shaded horizontal triangle cuts it at the height z = 0.5; it is a smaller copy of the bottom "
       "face.")


@figure("n2-tetrahedron-volume", size=(2.8, 2.4), view=VIEW, alt=ALT)
def tet(c):
    c.axes3(length=(2.5, 2.0, 1.6))
    O, P, Q, R = (0, 0, 0), (A, 0, 0), (0, B, 0), (0, 0, C)
    c.polygon3([O, P, Q], k=0.85, opacity=0.7, edge="ink", width=0.6)
    c.polygon3([P, Q, R], k=0.9, opacity=0.45, edge="ink", width=0.6)
    for u, v in [(O, R), (P, R), (Q, R)]:
        c.segment3(u, v, color="ink", width=0.6)
    cut = [(0, 0, Z0), (A * s, 0, Z0), (0, B * s, Z0)]
    c.polygon3(cut, k=0.5, opacity=0.85, edge="accent", width=0.8)
    c.label(P, "a", pos="below left", size="small")
    c.label(Q, "b", pos="above", size="small", gap=4)
    c.label(R, "c", pos="left", size="small")
    c.label((0, 0, Z0), "z", pos="left", size="small", color="accent")
