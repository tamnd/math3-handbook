"""N20, Chapter 11, fig:mnsr-scherk. The surface of Scherk, and the squares of its domain.

The surface is drawn in four pieces, bounded by the level line 0. The program checks the minimal surface equation, the
heights of the points and that u = 0 on the diagonals.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import FILL, tint

TOP, Q = 2.2, math.pi / 2


def u(x, y):
    return math.log(math.cos(x) / math.cos(y))


def level(x, t):
    """The y >= 0 with u(x, y) = t, for t >= 0. At |x| = pi/2 all levels meet."""
    return math.acos(min(1.0, math.cos(x) * math.exp(-t)))


for x, y in ((0.3, -0.8), (1.1, 0.4)):
    p, q = -math.tan(x), math.tan(y)
    assert abs((1 + q * q) * -(1 + p * p) + (1 + p * p) * (1 + q * q)) < 1e-12
    d = 1e-4
    assert abs((u(x + d, y) - 2 * u(x, y) + u(x - d, y)) / d ** 2 + 1 + p * p) < 1e-4
    assert abs(u(x, x)) < 1e-15 and abs(u(x, level(x, 1.3)) - 1.3) < 1e-12
XS, TS = Q * np.sin(np.linspace(-Q, Q, 21)), np.linspace(0, TOP, 9)
QUADS = []
for i in range(20):
    for j in range(8):
        up = [np.array([XS[a], level(XS[a], TS[b]), TS[b]])
              for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]
        for s in (1, -1):
            QUADS.append([p * (1, s, 1) for p in up])
            QUADS.append([np.array([s * p[1], p[0], -p[2]]) for p in up])
ALT = ("(a) A saddle surface over a square that is drawn with dashed lines at the height 0. Two opposite sides of "
       "the surface rise steeply and two fall steeply. They end in level curves. At the four corners of the square "
       "the edge of the surface is a vertical segment. (b) Five shaded squares of a chessboard, one in the middle "
       "and four that touch it at its corners. In the middle square two diagonals are drawn, and curved level lines "
       "in the four triangles between them, solid ones above and below, dashed ones on the left and on the right. "
       "The signs of infinity stand outside its sides, plus above and below, minus on the left and on the right.")


@figure("n20-mnsr-scherk", size=(FULL * 0.95, 2.7), panels=2, share=False, ratios=(1, 1), view=(-22, 26), alt=ALT)
def draw(a, b):
    square = [(-Q, -Q, 0), (Q, -Q, 0), (Q, Q, 0), (-Q, Q, 0)]
    light = np.array([0.35, -0.5, 0.8]) / np.linalg.norm([0.35, -0.5, 0.8])
    for p in sorted(QUADS, key=lambda p: float(a.camera.depth(np.mean(p, axis=0)))):
        n = np.cross(p[2] - p[0], p[3] - p[1])
        n = n / max(np.linalg.norm(n), 1e-12)
        a.path(p, closed=True, color="muted", width=0.25, layer=FILL,
               fill=tint("accent", 0.88 - 0.5 * abs(float(n @ light))))
    a.path(square, closed=True, color="ink", width=0.5, dash="dashed")
    b.camera = None
    b.view(-3 * Q - 0.1, 3 * Q + 0.1, -3 * Q - 0.1, 3 * Q + 0.1)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            if (i + j) % 2 == 0:
                assert math.cos(i * math.pi) * math.cos(j * math.pi) > 0
                x, y = i * math.pi, j * math.pi
                b.path([(x - Q, y - Q), (x + Q, y - Q), (x + Q, y + Q), (x - Q, y + Q)], closed=True, color="muted",
                       width=0.5, fill=tint("accent", 0.88 if i == j == 0 else 0.7), layer=FILL)
    s = Q * np.sin(np.linspace(-Q, Q, 61))
    for t in (0, 0.4, 1.0, 2.0):
        for sign in (1, -1):
            line = [(x, sign * level(x, t)) for x in s]
            if t == 0:
                b.segment((-Q, -sign * Q), (Q, sign * Q), color="accent", width=1.1)
            else:
                b.path(line, color="accent", width=0.8)
                b.path([(y, x) for x, y in line], color="ink", width=0.7, dash="densely dashed")
    for sign in (1, -1):
        b.label((0, sign * 1.32 * Q), r"+\infty", pos="center", size="footnotesize")
        b.label((sign * 1.42 * Q, 0), r"-\infty", pos="center", size="footnotesize")
