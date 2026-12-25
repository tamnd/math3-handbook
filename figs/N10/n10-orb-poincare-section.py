"""N10, Chapter 1, fig:orb-poincare-section. A flow in R^3 with a periodic orbit, a section and the return map.

The system is r' = a r (1 - r), theta' = 1, z' = -b z in cylindrical coordinates, with a = 0.12 and b = 0.1. The
circle r = 1, z = 0 is a periodic orbit of period 2 pi. The section is the half plane theta = 0, drawn as the square
0.3 <= x <= 1.5, -0.35 <= z <= 0.85 of the plane y = 0. The return map is
    P(r, z) = (r e^{2 pi a} / (1 - r + r e^{2 pi a}), z e^{-2 pi b}),
with the fixed point (1, 0) and derivative diag(e^{-2 pi a}, e^{-2 pi b}) there.

The program follows the orbit of (r, z) = (0.35, 0.7) for three turns with the exact solution, checks its returns
against P, and checks the derivative of P at (1, 0) by central differences to 1e-6.
"""

import math

from mhb.figlib import FULL, figure, style

A, B = 0.12, 0.1


def flow(r0, z0, t):
    e = math.exp(A * t)
    return r0 * e / (1 - r0 + r0 * e), z0 * math.exp(-B * t)


def P(r, z):
    return flow(r, z, 2 * math.pi)


R0, Z0 = 0.35, 0.7
RET = [(R0, Z0)]
for _ in range(3):
    RET.append(P(*RET[-1]))
for k, (r, z) in enumerate(RET):
    rr, zz = flow(R0, Z0, 2 * math.pi * k)
    assert abs(r - rr) < 1e-12 and abs(z - zz) < 1e-12
h = 1e-5
d_r = (P(1 + h, 0)[0] - P(1 - h, 0)[0]) / (2 * h)
d_z = (P(1, h)[1] - P(1, -h)[1]) / (2 * h)
assert abs(d_r - math.exp(-2 * math.pi * A)) < 1e-6 and abs(d_z - math.exp(-2 * math.pi * B)) < 1e-6
assert all(abs(1 - b[0]) < abs(1 - a[0]) and abs(b[1]) < abs(a[1]) for a, b in zip(RET, RET[1:]))


def xyz(r, z, t):
    return (r * math.cos(t), r * math.sin(t), z)


TS = [3 * 2 * math.pi * k / 900 for k in range(901)]
ORB = [xyz(*flow(R0, Z0, t), t) for t in TS]
CYC = [xyz(1, 0, 2 * math.pi * k / 200) for k in range(201)]

ALT = ("A picture in space. A grey vertical square, the section, stands on the positive x axis. An accent circle of "
       "radius 1 in the horizontal plane passes through the square. An ink orbit starts on the square above and "
       "inside the circle, winds around three times, coming down and out towards the circle, and crosses the "
       "square at three more points. Arrows on the square join each crossing to the next.")


@figure("n10-orb-poincare-section", size=(FULL, 2.3), view=(-55, 22), alt=ALT)
def section(c):
    c.axes3((1.7, 1.5, 1.0))
    c.polygon3([(0.3, 0, -0.35), (1.5, 0, -0.35), (1.5, 0, 0.85), (0.3, 0, 0.85)], fill="muted", k=0.85, opacity=0.6,
               edge="muted")
    c.path(CYC, color="accent", width=style.CURVE)
    c.path(ORB, color="ink", width=style.VECTOR)
    pts = [xyz(r, z, 0) for r, z in RET]
    for p, q in zip(pts, pts[1:]):
        c.arrow3(p, q, color="accent")
    for k, p in enumerate(pts):
        c.point(p, r=1.6)
    c.label(pts[0], r"\xi", pos="left", halo=True)
    c.label(pts[1], r"P(\xi)", pos="right", size="small", gap=4)
    c.text((1.5, 0, 0.85), "section", pos="above", size="footnotesize")
