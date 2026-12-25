"""A9, Chapter 8, fig:wgrp-gallery. Two galleries of A_2 from C to s_1 s_2(C).

The gallery of a word s_i1 ... s_ik is C, s_i1(C), s_i1 s_i2(C), and so on. The program finds its chambers and the
mirrors between neighbors. The word s_1 s_2 crosses two mirrors, once each. The word s_2 s_1 s_2 s_1 has the same
product and crosses the mirror of alpha_2 twice.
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
V = polar(1, 60)


def gallery(word):
    """The directions of the middle lines of the chambers, and the directions of the mirrors that are crossed."""
    at = [round(angle(act(word[:k], V))) for k in range(len(word) + 1)]
    cross = []
    for p, q in zip(at, at[1:]):
        step = (q - p + 180) % 360 - 180
        assert abs(step) == 60
        cross.append((p + step // 2) % 180)
    return at, cross


SHORT, LONG = gallery((1, 2)), gallery((2, 1, 2, 1))
assert SHORT == ([60, 120, 180], [90, 150])
assert LONG == ([60, 0, 300, 240, 180], [30, 150, 90, 30])

ALT = ("Two panels with the three dashed mirrors and the six chambers of A_2. The chamber C is shaded. In panel (a) a path "
       "goes counterclockwise from C over the chamber of s_1 to the chamber of s_1 s_2, and it crosses two mirrors. In "
       "panel (b) a path goes clockwise from C over the chambers of s_2, s_2 s_1 and s_2 s_1 s_2 to the same last "
       "chamber. It has four crossings, marked by dots, and the first and the last are on the same mirror, drawn "
       "thick.")


def name(w):
    return (" ".join(f"s_{i}" for i in w) + " C") if w else "C"


@figure("a9-wgrp-gallery", size=(5.2, 2.75), panels=2, alt=ALT)
def draw(a, b):
    for c, word, (at, cross) in ((a, (1, 2), SHORT), (b, (2, 1, 2, 1), LONG)):
        c.view(-2.3, 2.3, -2.05, 2.05)
        c.region([(0, 0)] + [polar(1.9, 30 + 4 * k) for k in range(16)], color="accent", k=0.85)
        for d in (30, 90, 150):
            twice = cross.count(d) == 2
            c.segment(polar(-1.9, d), polar(1.9, d), color="ink" if twice else "muted", width=1.3 if twice else 0.6,
                      dash="solid" if twice else "dashed")
        turn = 1 if (at[1] - at[0]) % 360 == 60 else -1
        n = len(word)
        c.curve([polar(0.85, 60 + turn * 60 * n * t / 60) for t in range(61)], color="accent", width=1.5, arrow="->")
        for k in range(n):
            c.point(polar(0.85, 60 + turn * (60 * k + 30)), r=2.0, color="accent")
        for k in range(n + 1):
            if k < n or c is a:
                c.label(polar(1.5, at[k]), name(word[:k]), pos="center", size="small", halo=k > 0)
        if c is b:
            c.label(polar(1.5, at[n]), name(word), pos="center", size="footnotesize", halo=True)
    a.caption = r"the word $s_1s_2$"
    b.caption = r"the word $s_2s_1s_2s_1$"
