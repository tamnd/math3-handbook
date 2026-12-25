"""A9, Chapter 8, fig:wgrp-b2-chambers. The eight chambers of B_2, each with the element w for which it is w(C).

The program applies the eight words to a vector of the fundamental chamber, reads the sector of the image, and checks
that the eight sectors are different.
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


SIMPLE = [(1.0, -1.0), (0.0, 1.0)]
WORDS = [(), (1,), (2,), (1, 2), (2, 1), (1, 2, 1), (2, 1, 2), (1, 2, 1, 2)]
V = polar(1, 22.5)
assert dot(V, SIMPLE[0]) > 0 and dot(V, SIMPLE[1]) > 0
AT = {round(angle(act(w, V)), 6): w for w in WORDS}
assert sorted(AT) == [22.5 + 45 * k for k in range(8)]
assert AT[202.5] == (1, 2, 1, 2) and near(act((1, 2, 1, 2), V), act((2, 1, 2, 1), V))

ALT = ("Four dashed mirror lines at angles of 45 degrees cut the plane into the eight chambers of B_2. The arrows of "
       "alpha_1, to the lower right, and of alpha_2, upward, are drawn. The chamber from 0 to 45 degrees is shaded and "
       "has the label e. Counterclockwise the other labels are s_1, s_1 s_2, s_1 s_2 s_1, s_1 s_2 s_1 s_2, s_2 s_1 "
       "s_2, s_2 s_1, s_2.")


def name(w):
    return " ".join(f"s_{i}" for i in w) or "e"


@figure("a9-wgrp-b2-chambers", size=(3.3, 3.1), alt=ALT)
def b2_chambers(c):
    c.view(-2.6, 2.6, -2.45, 2.45)
    c.region([(0, 0)] + [polar(2.3, 3 * k) for k in range(16)], color="accent", k=0.85)
    for d in (0, 45, 90, 135):
        c.segment(polar(-2.3, d), polar(2.3, d), color="muted", width=0.6, dash="dashed")
    for i, a in enumerate(SIMPLE):
        c.arrow((0, 0), (0.75 * a[0], 0.75 * a[1]), color="accent", width=1.2)
        c.label((0.75 * a[0], 0.75 * a[1]), rf"\alpha_{i + 1}", pos=(-90, 0)[i], color="accent", halo=True)
    for d, w in AT.items():
        c.label(polar(1.65, d), name(w), pos="center")
