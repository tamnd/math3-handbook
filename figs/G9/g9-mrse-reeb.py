"""G9, Chapter 6, fig:mrse-reeb. A diffeomorphism h of the circle and its extension H(tu) = t h(u) to the disc.

h is the map of angles t -> t + 0.5 cos t + 0.3 sin t. (a) Twelve points u on the circle and their images h(u). (b) The image
of a square grid of the disc under H. The two axes go to broken lines with a corner at the centre. The program checks that h is
a diffeomorphism and that H is not linear at the centre.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TAU = 2 * math.pi


def angle(t):
    return t + 0.5 * np.cos(t) + 0.3 * np.sin(t)


g = np.linspace(0, TAU, 721)
assert np.diff(angle(g)).min() > 0 and abs(angle(TAU) - angle(0) - TAU) < 1e-12


def big_h(x, y):
    t, s = np.arctan2(y, x), np.hypot(x, y)
    return np.stack([s * np.cos(angle(t)), s * np.sin(angle(t))], axis=-1)


CORNER = [math.degrees((angle(t + math.pi) - angle(t)) % TAU) for t in (0.0, math.pi / 2)]
assert all(abs(c - 180) > 15 for c in CORNER)
assert np.allclose(big_h(0.3, 0.4) * 2, big_h(0.6, 0.8))           # the images of the radii are straight

ALT = ("Two panels. On the left, two discs side by side with an arrow h from the first to the second. Twelve points are marked "
       "on the boundary of the first disc at equal distances, and their images on the boundary of the second are closer "
       "together at some places and wider apart at others. On the right, one disc with the image of a square grid. The lines "
       "are bent, and the images of the two axes are broken lines with a corner at the centre.")


@figure("g9-mrse-reeb", size=(FULL * 0.92, 2.0), panels=2, ratios=(1.7, 1.0), alt=ALT)
def reeb(a, b):
    a.view(-2.75, 2.75, -1.3, 1.3)
    left, right = np.array([-1.55, 0.0]), np.array([1.55, 0.0])
    for c in (left, right):
        a.circle(c, 1.0, color="ink", width=1.0, fill="muted!10")
    for k in range(12):
        t = TAU * k / 12
        col = "series2" if k % 3 == 0 else "series1"
        for c, w in ((left, t), (right, angle(t))):
            p = c + (math.cos(w), math.sin(w))
            a.segment(c, p, color=col if k % 3 == 0 else "light", width=0.9 if k % 3 == 0 else 0.6)
            a.point(p, color=col, r=1.9)
    a.arrow((-0.38, 0), (0.38, 0), color="ink", width=1.0)
    a.label((0, 0), "h", pos="above", gap=4)
    a.label(left + (0, -1), "D_2", pos="below", gap=4)
    a.label(right + (0, -1), "D_1", pos="below", gap=4)

    b.view(-1.15, 1.15, -1.3, 1.3)
    for k in range(-4, 5):
        c = k / 5
        w = math.sqrt(1 - c * c)
        s = np.concatenate([np.linspace(-w, 0, 41), np.linspace(0, w, 41)[1:]])
        for p in (big_h(s, np.full_like(s, c)), big_h(np.full_like(s, c), s)):
            if k == 0:
                b.path([p[0], (0, 0), p[-1]], color="series2", width=1.4)
            else:
                b.path(p, color="series1", width=0.7)
    b.circle((0, 0), 1.0, color="ink", width=1.0)
    b.point((0, 0), color="ink", r=1.8)
