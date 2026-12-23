"""N16, Chapter 3, fig:bkh-mean. The mean ergodic theorem for a rotation of R^3 about an axis.

U is the rotation by 50 degrees about the vertical axis. The program computes the averages A_N f for N up to 14. It
asserts that they keep the height of f and that their distance to the axis is |sin(N t/2)| / (N |sin(t/2)|) times the
distance of f, so that they tend to the projection Pf.
"""

import math

from mhb.figlib import FULL, figure

T = math.radians(50)
R, H, NMAX = 1.0, 1.25, 14
ORBIT = [(R * math.cos(n * T), R * math.sin(n * T), H) for n in range(NMAX)]
AVG = [tuple(sum(p[i] for p in ORBIT[:n]) / n for i in range(3)) for n in range(1, NMAX + 1)]
for n, (x, y, z) in enumerate(AVG, 1):
    assert abs(z - H) < 1e-12
    assert abs(math.hypot(x, y) - R * abs(math.sin(n * T / 2)) / (n * math.sin(T / 2))) < 1e-12
assert max(math.hypot(x, y) for x, y, _ in AVG[7:]) < 0.27

ALT = ("A vertical axis in space and a horizontal circle around it. Seven points of an orbit lie on the circle. The "
       "averages start at the first point of the orbit and move in turns to the point where the axis meets the plane "
       "of the circle.")


@figure("n16-bkh-mean", size=(FULL * 0.72, 3.1), view=(42, 26), alt=ALT)
def mean(c):
    ring = [(R * math.cos(2 * math.pi * k / 90), R * math.sin(2 * math.pi * k / 90), H) for k in range(90)]
    c.polygon3(ring, fill="accent", k=0.88, opacity=0.8, edge=None)
    p = c.camera.project
    c.polyline([p(q) for q in ring + ring[:1]], color="muted", width=0.6)
    c.segment(p((0, 0, 0)), p((0, 0, H)), color="ink", width=0.7)
    c.arrow(p((0, 0, H)), p((0, 0, 1.85)), color="ink", width=0.7)
    c.label(p((0, 0, 1.85)), "H^U", pos="above", gap=3)
    c.arrow(p((0, 0, 0)), p(ORBIT[0]), color="ink", width=0.9)
    for q in ORBIT[:7]:
        c.point(p(q), color="ink", r=1.6)
    c.label(p(ORBIT[0]), "f = A_1 f", pos="below left", gap=3)
    c.label(p(ORBIT[1]), "Uf", pos="below right", gap=3)
    c.label(p(ORBIT[2]), "U^2 f", pos="right", gap=4)
    c.label(p(ORBIT[3]), "U^3 f", pos="above right", gap=3)
    c.polyline([p(q) for q in AVG], color="accent", width=0.9)
    for q in AVG[1:]:
        c.point(p(q), color="accent", r=1.3)
    c.point(p((0, 0, H)), color="ink", r=1.8)
    c.label(p((0, 0, H)), "Pf", pos="above left", gap=4)
    c.label(p(AVG[1]), "A_2 f", pos="above", gap=3, size="footnotesize")
    c.point(p((0, 0, 0)), color="ink", r=1.4)
    c.label(p((0, 0, 0)), "0", pos="left", gap=4)
