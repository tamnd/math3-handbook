"""N3, Chapter 8, fig:cmap-shrinking-images.

The map f(z) = 0.6 R z + (1, 0.4) of the plane, where R turns by 40 degrees about the origin. It is a contraction
with the constant 0.6. The disc D has the centre (-1, -0.6) and the radius 1.2. Its images f(D), ..., f^5(D) are
discs with the radii 0.72, 0.432, 0.2592, 0.1555 and 0.0933, and their centres f^n(c) converge to the fixed point
p = (I - 0.6 R)^(-1) (1, 0.4).

The method: the program computes p by solving the 2 by 2 system, checks f(p) = p, and checks that the distance
from the centre of f^n(D) to p is 0.6^n times that of c.
"""

import math

from mhb.figlib import FULL, figure

A = math.radians(40)
S = 0.6
B = (1.0, 0.4)


def f(z):
    x, y = z
    return (S * (math.cos(A) * x - math.sin(A) * y) + B[0], S * (math.sin(A) * x + math.cos(A) * y) + B[1])


# p solves (I - S R) p = B.
M = ((1 - S * math.cos(A), S * math.sin(A)), (-S * math.sin(A), 1 - S * math.cos(A)))
DET = M[0][0] * M[1][1] - M[0][1] * M[1][0]
P = ((M[1][1] * B[0] - M[0][1] * B[1]) / DET, (-M[1][0] * B[0] + M[0][0] * B[1]) / DET)
assert math.dist(f(P), P) < 1e-14
C0, R0 = (-1.0, -0.6), 1.2
CS = [C0]
for _ in range(5):
    CS.append(f(CS[-1]))
for n, cn in enumerate(CS):
    assert abs(math.dist(cn, P) - S ** n * math.dist(C0, P)) < 1e-12
COLS = ("series1", "series2", "series3", "series4", "series5", "series5")
NAMES = ("D", "f(D)", "f^2(D)", "f^3(D)", "", "")
POS = ("below left", "below right", "right", "right", "", "")
ANG = {"below left": 225, "below right": 315, "right": 0}
ALT = ("A large disc D at the lower left, and five smaller discs f(D) to f^5(D), each 0.6 times as wide as the "
       "one before. The discs move in a turning path around a point p, and the smallest discs lie close to p.")


@figure("n3-cmap-shrinking-images", size=(FULL * 0.55, 2.3), aspect="equal", alt=ALT)
def shrinking(c):
    c.view(-2.35, 2.75, -1.9, 1.85)
    for n in range(6):
        r = R0 * S ** n
        cx, cy = CS[n]
        pts = [(cx + r * math.cos(t), cy + r * math.sin(t)) for t in [2 * math.pi * i / 120 for i in range(120)]]
        c.region(pts, color=COLS[n], edge=COLS[n])
        if NAMES[n]:
            a = math.radians(ANG[POS[n]])
            c.label((cx + r * math.cos(a), cy + r * math.sin(a)), NAMES[n], pos=POS[n], size="footnotesize",
                    color=COLS[n])
    c.point(P, "p", pos="left", r=1.5)
