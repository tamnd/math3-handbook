"""G8, Chapter 5, fig:jac-dexp.

(a) The tangent plane of the unit sphere at p, with the ray in the direction v, |v| = 2, and the square of side 0.3 with the centre
v and sides along and across the ray, divided into 3 x 3 squares. (b) The images under exp_p on the sphere.

The program computes the derivative of exp_p at v by differences. It checks the length 1 of the image of the unit vector along the ray, and
sin(2)/2 = 0.4546 for the unit vector across.
"""

import math

import numpy as np

from g8lcckit import Scene
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

P = np.array([0.0, -1.0, 0.0])
TILT = math.radians(35)
D = np.array([math.cos(TILT), 0.0, math.sin(TILT)])
E = -np.cross(P, D)
SIDE, R = 0.3, 2.0


def expo(x, y, s=1.0):
    """exp_p of the vector x D + y E, on the sphere of radius s."""
    r = math.hypot(x, y)
    return s * P if r == 0 else s * (math.cos(r) * P + math.sin(r) / r * (x * D + y * E))


h = 1e-5
along = np.linalg.norm(expo(R + h, 0) - expo(R - h, 0)) / (2 * h)
across = np.linalg.norm(expo(R, h) - expo(R, -h)) / (2 * h)
assert abs(along - 1) < 1e-8 and abs(across - math.sin(R) / R) < 1e-8 and abs(across - 0.4546) < 5e-5
LINES = np.linspace(-SIDE / 2, SIDE / 2, 4)
ALT = ("On the left a ray from the point 0 to the right with a small square at its end. On the right a sphere with a curve "
       "from p over its front to the right, with a small figure at its end that is as long as the square but half as wide.")


@figure("g8-jac-dexp", size=(FULL, 2.2), panels=2, ratios=(1.25, 1.0), share=False, view=(0, 12), alt=ALT)
def picture(a, b):
    a.camera = None
    a.path([(-0.35, -0.9), (2.5, -0.9), (2.5, 0.9), (-0.35, 0.9)], closed=True, color="muted", width=0.5)
    a.path([(0, 0), (R - SIDE / 2, 0)], color="ink", width=0.8)
    corners = [(R + i * SIDE / 2, j * SIDE / 2) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    a.path(corners, color="accent", width=1.2, closed=True, fill=tint("accent", 0.75))
    for c in LINES[1:-1]:
        a.path([(R + c, -SIDE / 2), (R + c, SIDE / 2)], color="accent", width=0.5)
        a.path([(R - SIDE / 2, c), (R + SIDE / 2, c)], color="accent", width=0.5)
    a.point((0, 0), "0", pos="below", r=1.7)
    a.label((1.0, 0), "2", pos="below", gap=3)
    a.label((R, SIDE / 2), "0.3", pos="above", gap=3)
    a.label((-0.35, 0.9), "T_pM", pos="below right", gap=3)
    s = Scene(b)
    ball = np.array([[math.cos(r) * P + math.sin(r) * (math.cos(t) * D + math.sin(t) * E) for t in np.linspace(0, 2 * math.pi, 37)]
                     for r in np.linspace(0, math.pi, 19)])
    s.surface(ball, color="light", width=0.05, k=(0.35, 0.95))
    s.curve([expo(x, 0, 1.004) for x in np.linspace(0, R - SIDE / 2, 41)], color="ink", width=0.8, bias=0.2)
    s.draw()
    ring = [expo(R + c, -SIDE / 2) for c in LINES] + [expo(R + SIDE / 2, c) for c in LINES[1:]]
    ring += [expo(R + c, SIDE / 2) for c in LINES[-2::-1]] + [expo(R - SIDE / 2, c) for c in LINES[-2:0:-1]]
    b.path(ring, color="accent", width=1.2, closed=True, fill=tint("accent", 0.75))
    for c in LINES[1:-1]:
        b.path([expo(R + c, y) for y in LINES], color="accent", width=0.5)
        b.path([expo(R + x, c) for x in LINES], color="accent", width=0.5)
    b.point(P, "p", pos="left", r=1.7)
