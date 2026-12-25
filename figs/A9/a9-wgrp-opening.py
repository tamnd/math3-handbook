"""A9, Chapter 8, fig:wgrp-opening. The hexagon of A_2 with its three mirrors and the elements of S_3 on the chambers.

The program takes e_1, e_2, e_3 projected to the plane with coordinate sum 0. For each permutation w of 1, 2, 3 it takes
the linear map with e_i -> e_w(i), and finds the image of the vector alpha_1 + alpha_2 of the fundamental chamber. The
six images lie on the middle lines of the six chambers.
"""

import math

from mhb.figlib import figure

S3 = math.sqrt(3)


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def reflect(v, a):
    """s_a(v) = v - 2(v, a)/(a, a) a."""
    c = 2 * dot(v, a) / dot(a, a)
    return (v[0] - c * a[0], v[1] - c * a[1])


def act(word, v):
    """The image of v under the product of the simple reflections in the word. The last letter acts first."""
    for i in reversed(word):
        v = reflect(v, SIMPLE[i - 1])
    return v


def polar(r, degrees):
    return (r * math.cos(math.radians(degrees)), r * math.sin(math.radians(degrees)))


def angle(v):
    return math.degrees(math.atan2(v[1], v[0])) % 360


def near(v, w):
    return math.dist(v, w) < 1e-9


E = [(0.5, S3 / 6), (-0.5, S3 / 6), (0.0, -S3 / 3)]          # e_1, e_2, e_3 projected to the plane of A_2
SIMPLE = [(E[0][0] - E[1][0], E[0][1] - E[1][1]), (E[1][0] - E[2][0], E[1][1] - E[2][1])]
assert near(SIMPLE[0], (1, 0)) and near(SIMPLE[1], (-0.5, S3 / 2))
CYCLE = {(1, 2, 3): "e", (2, 1, 3): r"(1\ 2)", (1, 3, 2): r"(2\ 3)", (2, 3, 1): r"(1\ 2\ 3)",
         (3, 1, 2): r"(1\ 3\ 2)", (3, 2, 1): r"(1\ 3)"}
AT = {}
for w, name in CYCLE.items():
    p, q = E[w[0] - 1], E[w[2] - 1]                         # alpha_1 + alpha_2 = e_1 - e_3 goes to e_w(1) - e_w(3)
    AT[round(angle((p[0] - q[0], p[1] - q[1])))] = name
assert AT == {60: "e", 120: r"(1\ 2)", 0: r"(2\ 3)", 180: r"(1\ 2\ 3)", 300: r"(1\ 3\ 2)", 240: r"(1\ 3)"}

ALT = ("A regular hexagon whose corners are the roots of A_2, with the root alpha_1 at the right corner and alpha_2 at "
       "the upper left corner. Three dashed mirror lines through the center meet the middles of the sides. They cut "
       "the hexagon into six chambers, one at each corner. From the right corner counterclockwise the chambers have "
       "the labels (2 3), e, (1 2), (1 2 3), (1 3), (1 3 2). The chamber of e is shaded.")


@figure("a9-wgrp-opening", size=(3.1, 2.9), alt=ALT)
def opening(c):
    R = 2.0
    c.view(-2.6, 2.6, -2.35, 2.35)
    c.region([(0, 0), polar(R * S3 / 2, 30), polar(R, 60), polar(R * S3 / 2, 90)], color="accent", k=0.85)
    c.polygon([polar(R, 60 * k) for k in range(6)], color="ink", width=0.9)
    for d in (30, 90, 150):
        c.segment(polar(-2.15, d), polar(2.15, d), color="muted", width=0.6, dash="dashed")
    for k in range(6):
        c.point(polar(R, 60 * k), r=1.5)
        c.label(polar(1.16, 60 * k), AT[60 * k], pos="center")
    c.label(polar(R, 0), r"\alpha_1", pos=0, color="accent")
    c.label(polar(R, 120), r"\alpha_2", pos=120, color="accent")
