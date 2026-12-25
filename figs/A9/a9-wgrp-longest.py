"""A9, Chapter 8, fig:wgrp-longest. The element w_0 in A_2 and in B_2.

The program applies w_0 = s_1 s_2 s_1 of A_2 and w_0 = s_1 s_2 s_1 s_2 of B_2 to the simple roots and to a vector of the
fundamental chamber. In B_2 each vector goes to its negative. In A_2 the simple roots are exchanged up to the sign.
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


SYSTEMS = {"A_2": ([(1.0, 0.0), (-0.5, S3 / 2)], (1, 2, 1), (30, 90)),
           "B_2": ([(1.0, -1.0), (0.0, 1.0)], (1, 2, 1, 2), (0, 45))}


def minus(v):
    return (-v[0], -v[1])


SIMPLE, W0, _ = SYSTEMS["A_2"]
assert near(act(W0, SIMPLE[0]), minus(SIMPLE[1])) and near(act(W0, SIMPLE[1]), minus(SIMPLE[0]))
SIMPLE, W0, _ = SYSTEMS["B_2"]
assert near(act(W0, SIMPLE[0]), minus(SIMPLE[0])) and near(act(W0, SIMPLE[1]), minus(SIMPLE[1]))

ALT = ("Two panels. Each shows the simple roots alpha_1 and alpha_2 in the accent color, the shaded fundamental chamber C "
       "and the opposite chamber w_0 C, also shaded. Panel (a), A_2: the root w_0(alpha_1) is -alpha_2 and "
       "w_0(alpha_2) is -alpha_1. Panel (b), B_2: w_0(alpha_1) is -alpha_1 and w_0(alpha_2) is -alpha_2, so w_0 is -1.")


@figure("a9-wgrp-longest", size=(5.2, 2.8), panels=2, alt=ALT)
def draw(a, b):
    global SIMPLE
    for c, (t, (simple, w0, (lo, hi))) in zip((a, b), SYSTEMS.items()):
        SIMPLE = simple
        c.view(-2.2, 2.2, -2.0, 2.0)
        for turn in (0, 180):
            c.region([(0, 0)] + [polar(1.75, turn + lo + (hi - lo) * k / 15) for k in range(16)], color="accent",
                     k=0.85 if turn == 0 else 0.93)
            c.label(polar(1.35, turn + (lo + hi) / 2), "C" if turn == 0 else "w_0C", pos="center")
        for i, r in enumerate(simple):
            q = act(w0, r)
            j = next(k for k in (0, 1) if near(q, minus(simple[k])))
            c.arrow((0, 0), r, color="accent", width=1.3)
            c.label(r, rf"\alpha_{i + 1}", pos=angle(r), color="accent")
            c.arrow((0, 0), q, color="ink", width=1.1)
            side = 90 if abs(q[1]) < 0.1 else angle(q)
            c.label(q, rf"w_0(\alpha_{i + 1}) = -\alpha_{j + 1}", pos=side, size="small", halo=True)
    a.caption = r"$A_2$"
    b.caption = r"$B_2$, where $w_0 = -1$"
