"""G14, Chapter 5, fig:sdua-ladder. Four conditions on a local ring, and three local rings that separate them."""

import numpy as np

from mhb.figlib import FULL, figure

# The ideal of the three axes needs three generators of degree 2: the monomials xy, xz, yz. Two equations would do for
# a complete intersection, because the height is 3 - 1 = 2.
QUADRICS = [(1, 1, 0), (1, 0, 1), (0, 1, 1)]
assert len([m for m in QUADRICS if sum(1 for e in m if e) == 2]) == 3 > 3 - 1
s = np.linspace(-0.92, 0.92, 81)
CUSP = np.stack([s**2, s**3], axis=1)
assert np.allclose(CUSP[:, 1] ** 2, CUSP[:, 0] ** 3)

BOXES = [("regular",), ("complete", "intersection"), ("Cohen-", "Macaulay"),
         ("equal dimensions,", "no embedded", "primes")]
WIDTH = [1.9, 2.5, 2.2, 3.2]
STEP = 1.05

ALT = ("Four boxes in a row with arrows from left to right: regular, complete intersection, Cohen-Macaulay, and "
       "equal dimensions with no embedded primes. Below the first arrow there is a curve with a cusp, below the "
       "second one three lines through one point, and below the third one two pieces of planes with one common "
       "point.")


@figure("g14-sdua-ladder", size=(FULL, 2.0), alt=ALT)
def ladder(c):
    x, mid = 0.0, []
    for k, (words, w) in enumerate(zip(BOXES, WIDTH)):
        c.region([(x, -0.75), (x + w, -0.75), (x + w, 0.75), (x, 0.75)], color="muted", k=0.94, edge="ink", width=0.7)
        for j, word in enumerate(words):
            low = 0.03 if set(word) & set("gjpqy") else 0      # half the depth of the letters, for equal base lines
            c.text((x + w / 2, 0.42 * ((len(words) - 1) / 2 - j) - low), word, size="footnotesize")
        if k < 3:
            c.arrow((x + w + 0.12, 0), (x + w + STEP - 0.12, 0), width=1.0)
            mid.append(x + w + STEP / 2)
        x += w + STEP
    y = -2.2
    a, b, d = mid
    c.polyline([(a - 0.5 + 1.3 * p, y + 1.0 * q) for p, q in CUSP], color="series1", width=1.3)
    c.point((a - 0.5, y), color="ink", r=2.0)
    for ang in (90, 210, 330):
        t = np.radians(ang)
        e = 0.95 * np.array([np.cos(t), np.sin(t)])
        c.segment((b - 0.4 * e[0], y - 0.4 * e[1]), (b + e[0], y + e[1]), color="series1", width=1.2)
    c.point((b, y), color="ink", r=2.0)
    c.region([(d, y), (d - 0.45, y + 0.6), (d - 1.4, y + 0.45), (d - 1.0, y - 0.5)], color="series1", k=0.8,
             edge="series1", width=0.8)
    c.region([(d, y), (d + 0.45, y + 0.65), (d + 1.4, y + 0.35), (d + 1.0, y - 0.55)], color="series2", k=0.8,
             edge="series2", width=0.8)
    c.point((d, y), color="ink", r=2.0)
