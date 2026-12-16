"""G2, Chapter 8, fig:rpp-disc-model. RP^2 as a disc with antipodal boundary points identified.

Each line through 0 in R^3 meets the closed upper half of the unit sphere: once if it is not horizontal, and in two
antipodal points of the equator if it is. Projecting the half-sphere straight down onto the disc x^2 + y^2 <= 1 gives
RP^2 as the disc with each boundary point glued to its antipode. A projective line, a plane through 0, becomes half of
an ellipse that ends at two antipodal boundary points, or a diameter. The band of the points near the diameter on
the x axis, with its two ends glued with a half turn, is a Moebius band. The program checks that the curves end at
antipodal points of the circle.
"""

import math

import numpy as np

from mhb.figlib import figure


def proj_line(n, k=200):
    """The image in the disc of the projective line with normal n: half of a great circle, projected."""
    n = np.asarray(n, float) / np.linalg.norm(n)
    u = np.cross(n, [0.0, 0.0, 1.0])
    u /= np.linalg.norm(u)
    v = np.cross(n, u)
    if v[2] < 0:
        v = -v
    ts = np.linspace(0, math.pi, k)
    pts = np.array([math.cos(t) * u + math.sin(t) * v for t in ts])
    return pts[:, :2]


T = math.radians(125)
ELL = proj_line((-math.sin(T), math.cos(T), 0.7))
assert abs(np.linalg.norm(ELL[0]) - 1) < 1e-9 and np.allclose(ELL[0], -ELL[-1])
assert min(np.linalg.norm(ELL[0] - (math.cos(T), math.sin(T))), np.linalg.norm(ELL[-1] - (math.cos(T), math.sin(T)))) < 1e-9
W = 0.22
A = math.asin(W)

ALT = ("A disc. A horizontal band through the centre is shaded; arrows at its left and right ends point in "
       "opposite directions, to show that the ends are glued with a half turn, which makes a Moebius band. A "
       "diameter runs along the middle of the band. A half ellipse, drawn in colour, joins two opposite "
       "points P and P' of the boundary.")


@figure("g2-rpp-disc-model", size=(2.8, 2.6), alt=ALT)
def disc(c):
    a = np.linspace(-A, A, 30)
    right = [(math.cos(t), math.sin(t)) for t in a]
    left = [(-math.cos(t), -math.sin(t)) for t in a]
    c.region(right + left, color="accent", k=0.8)
    c.circle((0.0, 0.0), 1.0, color="ink", width=1.0)
    c.segment((-1.0, 0.0), (1.0, 0.0), color="ink", width=0.9)
    c.curve(ELL, color="accent", width=1.2)
    c.arrow((1.12, -W), (1.12, W), color="muted", width=0.8)
    c.arrow((-1.12, W), (-1.12, -W), color="muted", width=0.8)
    c.point((math.cos(T), math.sin(T)), "P", pos="above left")
    c.point((-math.cos(T), -math.sin(T)), "P'", pos="below right")
