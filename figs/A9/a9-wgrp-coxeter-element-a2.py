"""A9, Chapter 8, fig:wgrp-coxeter-element-a2. The product c = s_1 s_2 of A_2 is the turn by 120 degrees and has order 3.

The program reflects a vector v first in the mirror of alpha_2 and then in the mirror of alpha_1, checks that the
result is v turned by 120 degrees, and that three such steps give v again.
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


SIMPLE = [(1.0, 0.0), (-0.5, S3 / 2)]
V = polar(1.6, 45)
STEP = act((2,), V)
CV = act((1, 2), V)
CCV = act((1, 2), CV)
assert [round(angle(x)) for x in (V, STEP, CV, CCV)] == [45, 15, 165, 285]
assert near(act((1, 2), CCV), V)

ALT = ("The three mirrors of A_2 are dashed. The mirrors of alpha_1 (vertical) and alpha_2 (30 degrees) are darker "
       "and labeled. A vector v at 45 degrees goes by s_2 to a thin arrow at 15 degrees, and by s_1 from there to cv at "
       "165 degrees. Curved arrows in the accent color show the turns by 120 degrees from v to cv, from cv to c squared v "
       "at 285 degrees, and back to v.")


@figure("a9-wgrp-coxeter-element-a2", size=(3.3, 3.1), alt=ALT)
def coxeter(c):
    c.view(-2.5, 2.5, -2.35, 2.35)
    for d in (30, 90, 150):
        c.segment(polar(-2.1, d), polar(2.1, d), color="muted" if d == 150 else "ink", width=0.6, dash="dashed")
    c.label(polar(2.1, 90), r"\text{mirror of }\alpha_1", pos=90, size="small")
    c.label(polar(-2.1, 30), r"\text{mirror of }\alpha_2", pos=-90, size="small")
    c.arrow((0, 0), STEP, color="muted", width=0.9)
    c.label(STEP, r"s_2v", pos=15, color="muted")
    for x, t in ((V, "v"), (CV, r"cv = s_1s_2v"), (CCV, r"c^2v")):
        c.arrow((0, 0), x, color="ink", width=1.2)
        c.label(x, t, pos=angle(x) if t != r"cv = s_1s_2v" else 100)
    for k in range(3):
        c.curve([polar(0.75, 45 + 120 * k + 4 + 112 * t / 40) for t in range(41)], color="accent", width=1.1, arrow="->")
    c.label(polar(0.75, 105), r"120^\circ", pos=105, color="accent", halo=True, size="small")
