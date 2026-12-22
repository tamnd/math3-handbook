"""A9, Chapter 8, fig:wgrp-inversions. The positive roots of A_2 that the element w = s_1 s_2 sends to negative roots.

The program applies s_2 and then s_1 to the three positive roots and checks that alpha_2 and alpha_1 + alpha_2, and no
other positive root, get a negative image.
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
POS = {r"\alpha_1": (1, 0), r"\alpha_2": (0, 1), r"\alpha_1 + \alpha_2": (1, 1)}


def vec(k):
    return tuple(k[0] * x + k[1] * y for x, y in zip(*SIMPLE))


def coefficients(v):
    k2 = v[1] / SIMPLE[1][1]
    return (round(v[0] + k2 / 2), round(k2))


IMAGE = {name: coefficients(act((1, 2), vec(k))) for name, k in POS.items()}
assert IMAGE == {r"\alpha_1": (0, 1), r"\alpha_2": (-1, -1), r"\alpha_1 + \alpha_2": (-1, 0)}
INV = [name for name, k in IMAGE.items() if min(k) < 0]
assert INV == [r"\alpha_2", r"\alpha_1 + \alpha_2"]

ALT = ("Two panels with a dashed line that separates the positive from the negative roots of A_2. Panel (a) has the three "
       "positive roots alpha_1, alpha_1 + alpha_2 and alpha_2 above the line. The roots alpha_2 and alpha_1 + alpha_2 "
       "are thick and in the accent color. Panel (b) has their images under w = s_1 s_2, a turn by 120 degrees. The "
       "image of alpha_1 is alpha_2, above the line. The images of alpha_2 and alpha_1 + alpha_2 are "
       "-alpha_1 - alpha_2 and -alpha_1, thick and below the line.")


@figure("a9-wgrp-inversions", size=(5.0, 2.6), panels=2, alt=ALT)
def inversions(a, b):
    for c in (a, b):
        c.view(-1.75, 1.75, -1.4, 1.45)
        c.segment(polar(-1.35, 150), polar(1.35, 150), color="muted", width=0.6, dash="dashed")
        c.point((0, 0), r=1.2)
    for name, k in POS.items():
        hot = name in INV
        v, w = vec(k), act((1, 2), vec(k))
        style = {"color": "accent" if hot else "ink", "width": 1.7 if hot else 0.9}
        a.arrow((0, 0), v, **style)
        a.label(v, name, pos=angle(v), color=style["color"])
        b.arrow((0, 0), w, **style)
        b.label(w, f"w({name})", pos=angle(w), color=style["color"])
    a.caption = r"positive roots"
    b.caption = r"their images under $w = s_1s_2$"
