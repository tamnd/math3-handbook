"""N7, Chapter 4, fig:hahn-supporting. A ball of the norm ||.||_3 and the supporting line of a norming functional.

For x = (1, 0.8) in the plane with ||y||_3 = (|y_1|^3 + |y_2|^3)^(1/3), the functional
f(y) = (x_1^2 y_1 + x_2^2 y_2)/||x||_3^2 has ||f|| = 1 and f(x) = ||x||_3, by the case of equality in Hoelder's
inequality. So the line f = ||x||_3 passes through x and leaves the ball of radius ||x||_3 on one side. The program
checks f(x) = ||x||_3, and f(y) <= ||x||_3 on many points of the sphere of radius ||x||_3.
"""

import math

from mhb.figlib import figure

X = (1.0, 0.8)


def norm3(y):
    return (abs(y[0]) ** 3 + abs(y[1]) ** 3) ** (1 / 3)


RX = norm3(X)
G = (X[0] ** 2 / RX ** 2, X[1] ** 2 / RX ** 2)


def f(y):
    return G[0] * y[0] + G[1] * y[1]


SPHERE = []
for i in range(720):
    t = 2 * math.pi * i / 720
    a, b = math.cos(t), math.sin(t)
    u = (math.copysign(abs(a) ** (2 / 3), a), math.copysign(abs(b) ** (2 / 3), b))
    SPHERE.append((RX * u[0] / norm3(u), RX * u[1] / norm3(u)))

assert abs(f(X) - RX) < 1e-12
assert abs((G[0] ** 1.5 + G[1] ** 1.5) ** (2 / 3) - 1) < 1e-12      # ||f|| is the l^(3/2) norm of G
assert all(f(y) <= RX + 1e-12 for y in SPHERE)
D = (-G[1], G[0])                                                    # the direction of the line f = RX

ALT = ("A rounded square around the origin, the ball of radius about 1.15 for the norm with index 3. A dot marks the "
       "point x = (1, 0.8) on its boundary in the first quarter. A straight line through x touches the ball there "
       "and leaves the whole ball on the side of the origin. An arrow from the origin shows the direction of f, "
       "normal to the line.")


@figure("n7-hahn-supporting", size=(2.6, 2.6), aspect="equal", alt=ALT)
def supporting(c):
    c.view(-1.6, 2.0, -1.6, 2.0)
    c.path([(-1.5, 0), (1.9, 0)], color="muted", width=0.4)
    c.path([(0, -1.5), (0, 1.9)], color="muted", width=0.4)
    c.region(SPHERE, color="series1", k=0.82, edge="series1", width=0.9)
    s = 1.6
    c.segment((X[0] - s * D[0] / math.hypot(*D), X[1] - s * D[1] / math.hypot(*D)),
              (X[0] + s * D[0] / math.hypot(*D), X[1] + s * D[1] / math.hypot(*D)), color="series2", width=1.0)
    c.arrow((0, 0), (0.9 * G[0], 0.9 * G[1]), color="ink", width=0.7)
    c.point(X, r=1.6)
    c.label(X, "x", pos="above right", size="footnotesize", gap=2)
    c.label((X[0] + 1.1 * D[0] / math.hypot(*D), X[1] + 1.1 * D[1] / math.hypot(*D)),
            r"f = \lVert x \rVert_3", pos="right", size="footnotesize", color="series2", gap=3)
    c.label((0.9 * G[0], 0.9 * G[1]), "f", pos="below right", size="footnotesize", gap=2)
