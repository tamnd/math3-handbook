"""G2, Chapter 2, fig:ipl-opening. A triangle and its images under four types of isometry.

The triangle T has the vertices (0, 0), (1, 0), (0.2, 0.65). The panels show its image under (a) the translation by
(1.2, 0.6), (b) the rotation about P = (1.2, -0.1) by -90 degrees, (c) the reflection in the line x = 1.15 and
(d) the glide reflection with axis y = -0.25 and vector (1.2, 0). The dot marks the image of the vertex (0, 0), so
that the orientation can be read off. The program checks that each map keeps the side lengths, and the sign of the
orientation of each image.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = np.array([[0.0, 0.0], [1.0, 0.0], [0.2, 0.65]])


def rot(t):
    return np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])


P = np.array([1.2, -0.1])
MAPS = {
    "translation": lambda x: x + np.array([1.2, 0.6]),
    "rotation": lambda x: P + rot(-math.pi / 2) @ (x - P),
    "reflection": lambda x: np.array([2.3 - x[0], x[1]]),
    "glide reflection": lambda x: np.array([x[0] + 1.2, -0.5 - x[1]]),
}


def orient(V):
    (a, b), (c, d) = V[1] - V[0], V[2] - V[0]
    return np.sign(a * d - b * c)


IMG = {k: np.array([f(v) for v in T]) for k, f in MAPS.items()}
for k, V in IMG.items():
    for i in range(3):
        assert abs(np.linalg.norm(V[i] - V[i - 1]) - np.linalg.norm(T[i] - T[i - 1])) < 1e-12
    assert orient(V) == (orient(T) if k in ("translation", "rotation") else -orient(T)), k

ALT = ("Four panels with the same grey triangle T and a coloured image of it. (a) The image is slid up and to the "
       "right, with an arrow for the translation. (b) The image is turned a quarter turn clockwise about a point P "
       "marked below the triangle. (c) The image is the mirror image in a vertical dashed line. (d) The image is "
       "flipped in a horizontal dashed line below the triangle and slid to the right along it. A dot marks one "
       "corner of T and the same corner of each image.")


def base(c):
    c.view(-0.35, 2.5, -1.25, 1.45)
    c.region(T, color="muted")
    c.polygon(T, color="muted")
    c.point(T[0], color="muted")
    c.label(T.mean(axis=0), "T", pos="center", color="muted")


def image(c, k):
    V = IMG[k]
    c.region(V, color="accent")
    c.polygon(V, color="accent")
    c.point(V[0], color="accent")
    c.caption = k


@figure("g2-ipl-opening", size=(FULL, 1.55), panels=4, alt=ALT)
def opening(a, b, r, g):
    for c, k in zip((a, b, r, g), MAPS):
        base(c)
        image(c, k)
    a.arrow(T[1] + np.array([0.06, 0.03]), IMG["translation"][1] - np.array([0.06, 0.03]), color="ink")
    b.point(P, "P", pos="below")
    b.arc(P, 0.45, 90, 140, color="ink", arrow="<-")
    r.segment((1.15, -1.05), (1.15, 1.35), color="ink", dash="dashed")
    r.label((1.15, 1.35), r"\ell", pos="right")
    g.segment((-0.3, -0.25), (2.45, -0.25), color="ink", dash="dashed")
    g.label((2.45, -0.25), r"\ell", pos="above left")
