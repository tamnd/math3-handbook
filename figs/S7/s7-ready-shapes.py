"""S7, front matter, fig:s7-ready-shapes. The shapes of questions 1 and 2 of the test "Are you ready?". (a) Six flat
shapes: A a long rectangle, B a triangle on one corner, C a circle, D a square turned by 30 degrees, E a triangle with a
square corner, F an upright rectangle. (b) Four solids: P a cylinder, Q a cube, R a cone, S a sphere.

Method: the corners of the turned square D come from its centre, its side and the angle of the turn; asserts check
that its four sides are equal and its corners square, and that E has a square corner, so the answers (triangles B and
E; rectangles A, D and F; square D) hold for the picture.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s7_front import DX, DY, LIGHT, SHADE, ellipse, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

GREY = tint("muted", 0.85)


def turned_square(cx, cy, side, deg):
    h = side / math.sqrt(2)
    return [(cx + h * math.cos(math.radians(deg + 45 + 90 * k)), cy + h * math.sin(math.radians(deg + 45 + 90 * k)))
            for k in range(4)]


D = turned_square(9.6, 0.85, 1.3, 30)
for k in range(4):
    p, q, r = (np.array(D[(k + i) % 4]) for i in range(3))
    assert abs(np.linalg.norm(q - p) - 1.3) < 1e-9 and abs(np.dot(p - q, r - q)) < 1e-9
E = [(10.9, 0.0), (12.7, 0.0), (10.9, 1.4)]
assert np.dot(np.subtract(E[1], E[0]), np.subtract(E[2], E[0])) == 0


@figure("s7-ready-shapes", size=(FULL, 2.6), panels=2, cols=1, share=False, alt="Six flat shapes A to F: three rectangles, one of them a turned square, two triangles and a circle. Four solids P to S: a cylinder, a cube, a cone and a sphere.")
def ready_shapes(a, b):
    kid(a)
    kid(b)
    rect(a, 0, 0, 3, 1.2, fill=LIGHT)
    a.text((1.5, 0.6), "A")
    a.polygon([(4.0, 1.6), (5.6, 1.6), (4.6, 0.0)], fill=LIGHT)
    a.text((4.73, 1.07), "B")
    a.circle((7.2, 0.8), 0.8, fill=LIGHT)
    a.text((7.2, 0.8), "C")
    a.polygon(D, fill=LIGHT)
    a.text((9.6, 0.85), "D")
    a.polygon(E, fill=LIGHT)
    a.right_angle(E[0], E[1], E[2], s=6)
    a.text((11.45, 0.45), "E")
    rect(a, 13.4, 0, 14.4, 1.9, fill=LIGHT)
    a.text((13.9, 0.95), "F")
    a.caption = "flat shapes"

    # P: a cylinder
    x, rx, ry, y0, y1 = 0.8, 0.75, 0.22, 0.3, 2.0
    b.polygon(ellipse(x, y0, rx, ry, 180, 360) + [(x + rx, y1), (x - rx, y1)], fill=GREY)
    b.polygon(ellipse(x, y1, rx, ry), fill=LIGHT)
    b.path(ellipse(x, y0, rx, ry, 0, 180), color="muted", width=0.4, dash="hidden")
    b.text((x, -0.25), "P")
    # Q: a cube
    s, x0 = 1.4, 3.0
    P = lambda u, v, w: (x0 + u + DX * v, 0.1 + w + DY * v)  # noqa: E731
    b.polygon([P(0, 0, 0), P(s, 0, 0), P(s, 0, s), P(0, 0, s)], fill=LIGHT)
    b.polygon([P(0, 0, s), P(s, 0, s), P(s, s, s), P(0, s, s)], fill=tint("accent", 0.9))
    b.polygon([P(s, 0, 0), P(s, s, 0), P(s, s, s), P(s, 0, s)], fill=SHADE)
    b.text((x0 + s / 2 + 0.3, -0.25), "Q")
    # R: a cone
    cx, rx, ry, yb, apex = 6.6, 0.8, 0.22, 0.3, 2.1
    b.polygon(ellipse(cx, yb, rx, ry, 180, 360) + [(cx, apex)], fill=GREY)
    b.path(ellipse(cx, yb, rx, ry, 0, 180), color="muted", width=0.4, dash="hidden")
    b.text((cx, -0.25), "R")
    # S: a sphere
    sx, sy, r = 9.1, 1.05, 0.95
    b.circle((sx, sy), r, fill=LIGHT)
    b.path(ellipse(sx, sy, r, 0.25, 180, 360), color="muted", width=0.5)
    b.path(ellipse(sx, sy, r, 0.25, 0, 180), color="muted", width=0.4, dash="hidden")
    b.text((sx, -0.25), "S")
    b.caption = "solid shapes"
