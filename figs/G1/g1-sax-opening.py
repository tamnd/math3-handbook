"""G1, Chapter 6, fig:sax-opening. Three separation properties: two points, a point and a closed set, two closed sets.

Each panel is a box for the space X. Points are dots, closed sets are filled ellipses, and the open sets that separate
them are dashed ellipses or circles round them. An ellipse is given by its centre and half axes. The program checks
that each closed set or point lies inside its open set, and that the two open sets of a panel do not meet, by testing
a grid of points of the box against both shapes.
"""

import numpy as np

from mhb.figlib import FULL, figure

BOX = (-1.6, -1.1, 1.6, 1.1)


def inside(e, p):
    (cx, cy), (a, b) = e
    return ((p[0] - cx) / a) ** 2 + ((p[1] - cy) / b) ** 2 < 1


def disjoint(e, f):
    xs = np.linspace(BOX[0], BOX[2], 161)
    ys = np.linspace(BOX[1], BOX[3], 111)
    return not any(inside(e, (x, y)) and inside(f, (x, y)) for x in xs for y in ys)


def contains(big, small):
    (cx, cy), (a, b) = small
    ts = np.linspace(0, 2 * np.pi, 90)
    return all(inside(big, (cx + a * np.cos(t), cy + b * np.sin(t))) for t in ts)


PTS = [(-0.75, 0.0), (0.75, 0.0)]
OPEN_A = [(PTS[0], (0.6, 0.6)), (PTS[1], (0.6, 0.6))]
F_B = ((0.55, 0.0), (0.45, 0.65))
X_B = (-0.85, 0.1)
OPEN_B = [((0.55, 0.0), (0.75, 0.92)), (X_B, (0.55, 0.55))]
F_C = ((-0.7, 0.05), (0.42, 0.6))
G_C = ((0.7, -0.05), (0.38, 0.55))
OPEN_C = [((-0.7, 0.05), (0.66, 0.88)), ((0.7, -0.05), (0.62, 0.84))]

for opens in (OPEN_A, OPEN_B, OPEN_C):
    assert disjoint(*opens)
    for e in opens:
        (cx, cy), (a, b) = e
        assert BOX[0] < cx - a and cx + a < BOX[2] and BOX[1] < cy - b and cy + b < BOX[3]
assert all(inside(e, p) for e, p in zip(OPEN_A, PTS))
assert contains(OPEN_B[0], F_B) and inside(OPEN_B[1], X_B)
assert contains(OPEN_C[0], F_C) and contains(OPEN_C[1], G_C)

ALT = ("Three boxes side by side, each standing for a space X. In the first, two points x and y, each in a dashed "
       "circle, and the circles do not meet. In the second, a point x in a dashed circle and a shaded closed set F "
       "in a dashed oval, and the two do not meet. In the third, two shaded closed sets F and G, each in a dashed "
       "oval, and the ovals do not meet.")


def ellipse(e, n=120):
    (cx, cy), (a, b) = e
    return [(cx + a * np.cos(t), cy + b * np.sin(t)) for t in np.linspace(0, 2 * np.pi, n, endpoint=False)]


def frame(c):
    c.view(BOX[0] - 0.05, BOX[2] + 0.05, BOX[1] - 0.05, BOX[3] + 0.05)
    c.rounded_rect(*BOX, r=0.15, color="muted", width=0.6)
    c.label((BOX[2] - 0.16, BOX[3] - 0.16), "X", pos="center", size="scriptsize", color="muted")


def opening(c, e, name, pos):
    c.path(ellipse(e), color="ink", width=0.7, dash="dashed", closed=True)
    (cx, cy), (a, b) = e
    # a tall set leaves no room under it above the frame, so its name goes by its lower right side
    at = (cx + a * np.cos(np.radians(-50)), cy + b * np.sin(np.radians(-50))) if pos == "below right" else (cx, cy - b)
    c.label(at, name, pos=pos, size="scriptsize", gap=2)


def closed(c, e, name):
    c.region(ellipse(e), color="accent", k=0.65, edge="accent")
    c.label(e[0], name, pos="center", size="footnotesize", color="accent")


@figure("g1-sax-opening", size=(FULL, 1.75), panels=3, alt=ALT)
def separation(a, b, d):
    frame(a)
    for e, p, n, u in zip(OPEN_A, PTS, ("x", "y"), ("U", "V")):
        opening(a, e, u, "below")
        a.point(p, n, pos="above", r=1.5)
    frame(b)
    closed(b, F_B, "F")
    opening(b, OPEN_B[0], "U", "below right")
    opening(b, OPEN_B[1], "V", "below")
    b.point(X_B, "x", pos="above", r=1.5)
    frame(d)
    closed(d, F_C, "F")
    closed(d, G_C, "G")
    opening(d, OPEN_C[0], "U", "below right")
    opening(d, OPEN_C[1], "V", "below right")
