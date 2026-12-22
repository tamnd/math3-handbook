"""A9, Chapter 8, fig:wgrp-g2-chambers. The twelve chambers of G_2 labeled by words in s_1 and s_2.

The program applies the twelve alternating words with at most six letters to a vector of the fundamental chamber and
reads the sectors of the images. The word 121212 and the word 212121 give the same element.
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


SIMPLE = [(1.0, 0.0), (-1.5, S3 / 2)]
WORDS = [()] + [tuple(1 + (a + j) % 2 for j in range(k)) for k in range(1, 7) for a in (0, 1)][:-1]
V = polar(1, 75)
assert len(WORDS) == 12 and dot(V, SIMPLE[0]) > 0 and dot(V, SIMPLE[1]) > 0
AT = {round(angle(act(w, V))): w for w in WORDS}
assert sorted(AT) == [15 + 30 * k for k in range(12)]
assert AT[255] == (1, 2, 1, 2, 1, 2) and near(act((1, 2) * 3, V), act((2, 1) * 3, V))

ALT = ("Six dashed mirror lines at angles of 30 degrees cut the plane into the twelve chambers of G_2. The chamber from "
       "60 to 90 degrees is shaded and has the label e. Counterclockwise from it the labels are the words 1, 12, 121, "
       "1212, 12121 and 121212, and clockwise they are 2, 21, 212, 2121 and 21212. A digit i stands for s_i.")


@figure("a9-wgrp-g2-chambers", size=(3.5, 3.4), alt=ALT)
def g2_chambers(c):
    c.view(-2.75, 2.75, -2.65, 2.65)
    c.region([(0, 0)] + [polar(2.5, 60 + 2 * k) for k in range(16)], color="accent", k=0.85)
    for d in range(0, 180, 30):
        c.segment(polar(-2.5, d), polar(2.5, d), color="muted", width=0.6, dash="dashed")
    for i, a in enumerate(SIMPLE):
        c.arrow((0, 0), (0.75 * a[0], 0.75 * a[1]), color="accent", width=1.2)
        c.label((0.75 * a[0], 0.75 * a[1]), rf"\alpha_{i + 1}", pos=(-55, 100)[i], color="accent", halo=True,
                size="footnotesize")
    for d, w in AT.items():
        c.label(polar(2.02, d), "".join(map(str, w)) or "e", pos="center", size="footnotesize" if len(w) > 4 else "")
