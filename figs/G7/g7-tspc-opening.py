"""G7, Chapter 5, fig:tspc-opening. The cone xz = y^2 with its tangent plane at one point.

With x = Z + X, z = Z - X, y = Y the cone is X^2 + Y^2 = Z^2, and the figure draws it with the Z-axis upright. The program
checks that the plane is tangent at p and contains the line through p and the vertex.
"""

import math

from mhb.figlib import WIDE, figure, tint

AZ, EL = -60, 14
A0 = math.radians(AZ + 38)
D, W = (math.cos(A0), math.sin(A0), 1.0), (-math.sin(A0), math.cos(A0), 0.0)
N = 48
ring = [(math.cos(2 * math.pi * i / N), math.sin(2 * math.pi * i / N)) for i in range(N + 1)]
F = lambda X, Y, Z: (Z + X) * (Z - X) - Y * Y
on = lambda s, w: tuple(s * d + w * e for d, e in zip(D, W))
P = on(0.62, 0)
for s in (-1.0, 0.3, 0.62, 1.1):
    assert abs(F(*on(s, 0))) < 1e-12                            # the whole line lies on the cone
grad = (-2 * P[0], -2 * P[1], 2 * P[2])
assert abs(sum(a * b for a, b in zip(grad, D))) < 1e-12 and abs(sum(a * b for a, b in zip(grad, W))) < 1e-12

ALT = ("A double cone with an upright axis and the vertex o in the middle. A plane touches the cone along a line that goes "
       "through the vertex and through a point p on the upper part.")


@figure("g7-tspc-opening", size=(WIDE * 0.62, 2.5), view=(AZ, EL), alt=ALT)
def opening(c):
    for sgn in (1, -1):
        for (a, b), (a1, b1) in zip(ring, ring[1:]):
            c.polygon3([(0, 0, 0), (a, b, sgn), (a1, b1, sgn)], fill="accent", k=0.76 if sgn > 0 else 0.68, opacity=1.0,
                       edge=tint("accent", 0.55), width=0.2)
    c.polygon3([on(-1.05, -0.95), on(-1.05, 0.95), on(1.2, 0.95), on(1.2, -0.95)], fill="muted", k=0.82, opacity=0.75,
               edge="muted")
    c.segment(on(-0.02, 0), on(1.2, 0), color="ink", width=1.0)
    c.point(P, color="ink")
    c.point((0, 0, 0), color="ink")
    c.label(P, "p", pos="right", gap=4)
    c.label((0, 0, 0), "o", pos="left", gap=6)
