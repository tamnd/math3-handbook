"""G12, Chapter 1, fig:gliea-coset.

The sets U^k of the products of k elements of U, the arc of the angles from -0.5 to 0.5 radian. (a) In the circle group,
for k = 1 to 7, as rings from the inside to the outside. (b) In O(2), with the rotations on the left circle and the
reflections on the right one.

The program takes products of k angles from a grid in U and checks that they fill the arc from -0.5 k to 0.5 k, and that
k = 7 is the first one that covers the circle. It checks that products of rotations have the determinant 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

W, K = 0.5, 7
grid = np.linspace(-W, W, 11)
sums = np.array([0.0])
for k in range(1, K + 1):
    sums = np.unique(np.round((sums[:, None] + grid[None, :]).ravel(), 9))
    assert abs(sums.min() + W * k) < 1e-9 and abs(sums.max() - W * k) < 1e-9 and np.diff(sums).max() < 0.1 + 1e-9
    assert (W * k > math.pi) == (k == K)
for t in sums[::20]:
    assert abs(np.linalg.det([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]) - 1) < 1e-12
ALT = ("On the left seven rings. The inner one is a short arc at the right, each next one is longer, and the outer "
       "one is a whole circle. On the right two circles: the left one is solid with the point e in the middle of a "
       "thick arc U, the right one is dashed.")


@figure("g12-gliea-coset", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.5), share=False, alt=ALT)
def coset(l, r):
    for k in range(1, K + 1):
        rad = 1 + 0.13 * (k - 1)
        if k == K:
            l.circle((0, 0), rad, color="accent", width=1.4)
        else:
            l.arc((0, 0), rad, -math.degrees(W * k), math.degrees(W * k), color="accent" if k % 2 else "ink", width=1.4)
    l.label((1, 0), "U", pos="left", gap=4)
    l.label((-1.78, 0), "U^7", pos="right", gap=9)
    r.circle((-1.5, 0), 1.0, color="accent", width=1.4)
    r.circle((1.5, 0), 1.0, color="ink", width=1.0, dash="dashed")
    r.arc((-1.5, 0), 1.0, -math.degrees(W), math.degrees(W), color="accent", width=3.0)
    r.point((-0.5, 0), "e", pos="right", gap=5)
    r.label((-0.5 - 0.05, 0.25), "U", pos="left", gap=4)
    r.text((-1.5, -1.0), "rotations", pos="below", gap=5)
    r.text((1.5, -1.0), "reflections", pos="below", gap=5)
    l.caption, r.caption = "$U(1)$", "$O(2)$"
