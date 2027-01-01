"""G27, Chapter 6, fig:eucd-cantor-manifold. A circle separates the square; two discs that touch at a point.

Left: the square I^2, drawn as [0, 2] x [0, 2], and the circle L of radius 1/4 about the centre (radius 0.5 in the
drawing), with the inside U and the outside W. Right: two closed discs of radius 0.8 about (3.5, 1) and (5.1, 1); the
program checks that they touch at the single point p = (4.3, 1). The label of p sits above the cusp between the
discs, with a thin leader line, and the program checks that each label keeps a distance from all circles and sides.
"""

import math

from mhb.figlib import FULL, figure, tint

C0, R0 = (1.0, 1.0), 0.5
C1, C2, R = (3.5, 1.0), (5.1, 1.0), 0.8
assert abs(math.dist(C1, C2) - 2 * R) < 1e-12
P = ((C1[0] + C2[0]) / 2, 1.0)
assert abs(math.dist(P, C1) - R) < 1e-12 and abs(math.dist(P, C2) - R) < 1e-12

PL = (P[0], 2.05)
LEAD = ((P[0], 1.93), (P[0], 1.06))
LABELS = {"L": (C0[0] + 0.75 * math.cos(math.pi / 4), C0[1] + 0.75 * math.sin(math.pi / 4)), "U": C0,
          "W": (0.3, 0.3), "D_1": C1, "D_2": C2, "p": PL}


def clearance(q):
    d = [abs(math.dist(q, C0) - R0), abs(math.dist(q, C1) - R), abs(math.dist(q, C2) - R)]
    if q[0] < 2.5:
        d += [q[0], 2 - q[0], q[1], 2 - q[1]]
    return min(d)


for name, q in LABELS.items():
    assert clearance(q) > 0.24, (name, clearance(q))
# the leader stays between the two discs and does not reach p
for k in range(11):
    y = LEAD[1][1] + k * (LEAD[0][1] - LEAD[1][1]) / 10
    assert math.dist((P[0], y), C1) > R and math.dist((P[0], y), C2) > R

ALT = ("Two drawings side by side. Left: a square with a circle L inside it; U marks the inside of the circle and W "
       "the part of the square outside it. Right: two equal discs D_1 and D_2 that touch at one point p, which a "
       "short line connects to its label above.")


@figure("g27-eucd-cantor-manifold", size=(FULL * 0.8, 2.0), panels=1, alt=ALT)
def plot(c):
    c.region([(0, 0), (2, 0), (2, 2), (0, 2)], color="muted", k=0.88, edge="ink")
    c.circle(C0, R0, color="accent", width=1.4)
    c.circle(C1, R, color="ink", width=0.9, fill=tint("muted", 0.8))
    c.circle(C2, R, color="ink", width=0.9, fill=tint("muted", 0.8))
    c.segment(*LEAD, color="muted", width=0.5)
    c.point(P, color="accent", r=2.0)
    for name, q in LABELS.items():
        c.label(q, name, pos="center", color="accent" if name in ("L", "p") else "ink")
    c.view(-0.2, 6.1, -0.1, 2.3)
