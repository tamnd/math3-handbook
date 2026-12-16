"""G1, Chapter 4, fig:tcon-open-set. An open set of the plane, its components and a path in one of them.

The open set U is the union of three disjoint open blobs C_1, C_2, C_3, each given in polar form about its centre by
r < R (1 + a cos(k t + f)). A path in C_1 joins two of its points; it is a smooth curve, and the program checks that
each of its sampled points lies in C_1, and that the closures of the blobs are disjoint (on a sample of points).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

BLOBS = [((-1.2, 0.0), 0.9, 0.22, 3, 0.4), ((0.75, 0.35), 0.55, 0.18, 4, 0.0), ((0.9, -0.75), 0.35, 0.2, 2, 1.0)]


def rad(b, t):
    (_, r, a, k, f) = b
    return r * (1 + a * math.cos(k * t + f))


def inside(b, p):
    d = np.asarray(p) - np.asarray(b[0])
    return np.hypot(*d) < rad(b, math.atan2(d[1], d[0]))


def outline(b, s=1.0, n=240):
    return [(b[0][0] + s * rad(b, t) * math.cos(t), b[0][1] + s * rad(b, t) * math.sin(t))
            for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]


PATH = [(-1.2 + 0.7 * math.cos(t), 0.45 * math.sin(2 * t) - 0.1) for t in np.linspace(2.6, 6.0, 80)]
assert all(inside(BLOBS[0], p) for p in PATH)
for i in range(3):
    for j in range(i + 1, 3):
        assert not any(inside(BLOBS[j], p) for p in outline(BLOBS[i], 1.0))
        assert not any(inside(BLOBS[i], p) for p in outline(BLOBS[j], 1.0))
ALT = ("Three separate shaded blobs with dashed outlines, labelled C_1 (large, on the left), C_2 and C_3 (small, on "
       "the right). Inside C_1 a coloured curve joins two dots.")


@figure("g1-tcon-open-set", size=(FULL * 0.8, 2.0), alt=ALT)
def open_set(c):
    c.view(-2.3, 1.5, -1.25, 1.1)
    for b, name in zip(BLOBS, ("C_1", "C_2", "C_3")):
        c.region(outline(b), color="accent", k=0.8, edge=None)
        c.path(outline(b), color="accent", width=0.7, dash="dashed", closed=True)
        c.label((b[0][0], b[0][1] + (0.55 if name == "C_1" else 0.0)), name, pos="center", size="footnotesize")
    c.path(PATH, color="ink", width=1.0, smooth=True)
    c.point(PATH[0], r=1.7)
    c.point(PATH[-1], r=1.7)
