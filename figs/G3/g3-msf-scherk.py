"""G3, Chapter 11, fig:msf-scherk.

Left: Scherk's graph h(x, y) = log(cos y / cos x) (eq:msf-scherk) over the square |x|, |y| < pi/2, cut at the heights
+-2, and the two diagonals y = +-x at height 0. Right: the graphs of the same formula over the four squares of the
chessboard with the centres (0, 0), (pi, pi), (2 pi, 0) and (pi, -pi), where cos x cos y > 0, and the vertical lines
over the four corners where two of them meet, cut at the same heights.

The method: each graph is a grid of faces, and each face is cut by the planes z = +-2 before it is drawn. The program
checks the minimal surface equation (1 + q^2) r - 2 p q s + (1 + p^2) t = 0 with the exact derivatives of h at some
points of each square, and h(x, x) = 0.
"""

import math

import numpy as np

from g3kit import Scene
from mhb.figlib import FULL, figure

CUT = 2.0
CENTRES = [(0.0, 0.0), (math.pi, math.pi), (2 * math.pi, 0.0), (math.pi, -math.pi)]
CORNERS = [(math.pi / 2, math.pi / 2), (3 * math.pi / 2, math.pi / 2), (3 * math.pi / 2, -math.pi / 2),
           (math.pi / 2, -math.pi / 2)]


def h(x, y):
    return math.log(math.cos(y) / math.cos(x))


for cx, cy in CENTRES:
    for dx, dy in ((0.3, -0.7), (-1.2, 0.4), (0.9, 1.1)):
        x, y = cx + dx, cy + dy
        assert math.cos(x) * math.cos(y) > 0
        p, q = math.tan(x), -math.tan(y)
        r, t, s = 1 / math.cos(x) ** 2, -1 / math.cos(y) ** 2, 0.0
        assert abs((1 + q * q) * r - 2 * p * q * s + (1 + p * p) * t) < 1e-9
    assert abs(h(cx + 0.4, cy + 0.4)) < 1e-12 and abs(h(cx + 0.4, cy - 0.4)) < 1e-12


def clip(poly, lo, hi):
    """The part of the polygon poly with lo <= z <= hi, by cutting with the two planes in turn."""
    for sgn, c in ((1, lo), (-1, hi)):
        out = []
        for i in range(len(poly)):
            p, q = poly[i], poly[(i + 1) % len(poly)]
            fp, fq = sgn * (p[2] - c), sgn * (q[2] - c)
            if fp >= 0:
                out.append(p)
            if fp * fq < 0:
                out.append(p + (q - p) * fp / (fp - fq))
        poly = out
        if not poly:
            break
    return poly


def piece(s, cx, cy, n):
    """The graph over the square with the centre (cx, cy), cut at the heights +-CUT, as faces of the scene s."""
    from mhb.figlib.tikz import tint
    e = 1e-9
    g = np.linspace(-math.pi / 2 + e, math.pi / 2 - e, n + 1)
    P = np.array([[[cx + a, cy + b, h(cx + a, cy + b)] for b in g] for a in g])
    for i in range(n):
        for j in range(n):
            q = [P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]]
            c = clip(q, -CUT, CUT)
            if len(c) < 3:
                continue
            nn = np.cross(q[2] - q[0], q[3] - q[1])
            k = abs(nn @ s.light) / np.linalg.norm(nn)
            fill = tint("accent", 0.85 - 0.65 * k)
            s.items.append((s.depth(np.mean(c, axis=0)), "face", (np.array(c), fill, "accent", 0.04, None)))


ALT = ("Two panels. Left: a saddle shaped surface over a square that rises steeply along two opposite sides and falls "
       "steeply along the other two, with two straight lines crossing at its centre. Right: four such pieces over "
       "four squares that touch at their corners, joined by vertical lines over the corners.")


@figure("g3-msf-scherk", size=(FULL, 2.1), panels=2, share=False, ratios=(1, 1.4), view=(-30, 35), alt=ALT)
def scherk(a, b):
    s = Scene(a)
    piece(s, 0, 0, 60)
    d = math.pi / 2 - 0.05
    for sg in (1, -1):
        s.curve([np.array([-d, -sg * d, 0]), np.array([d, sg * d, 0])], color="ink", width=0.9, bias=0.02)
    s.draw()
    s = Scene(b)
    for cx, cy in CENTRES:
        piece(s, cx, cy, 40)
    for x, y in CORNERS:
        s.curve([np.array([x, y, z]) for z in np.linspace(-CUT, CUT, 13)], color="ink", width=0.9, bias=0.02)
    s.draw()
