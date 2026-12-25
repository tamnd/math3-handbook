"""G5, Chapter 8, fig:cell-local-degree. The local degrees of z -> z^3 on the circle.

(a) The source circle with the three cube roots of unity x_0, x_1, x_2, and round each a small arc of half angle
DELTA, drawn with a counterclockwise arrow. (b) The target circle with the point 1 and the small arc of half angle
3 DELTA round it, with a counterclockwise arrow. The program checks that each small arc maps onto the arc round 1 with
the same direction (the angle is multiplied by 3 > 0), that the three arcs are disjoint, and that the sum of the
local degrees is 3.
"""

import numpy as np

from mhb.figlib import FULL, figure

DELTA = np.radians(16)
ROOTS = [2 * np.pi * k / 3 for k in range(3)]


def f(theta):
    return np.mod(3 * theta + np.pi, 2 * np.pi) - np.pi      # the angle of z^3, in (-pi, pi]


LOCAL = []
for r in ROOTS:
    s = np.linspace(r - DELTA, r + DELTA, 50)
    img = f(s)
    assert np.allclose(img, 3 * (s - r))                       # the arc goes onto the arc round 1
    LOCAL.append(int(np.sign(img[-1] - img[0])))
assert LOCAL == [1, 1, 1] and sum(LOCAL) == 3
assert 2 * DELTA < 2 * np.pi / 3                               # the arcs are disjoint

ALT = ("Two circles. On the left circle three points x zero, x one, x two, equally spaced, each inside a short "
       "highlighted arc with a counterclockwise arrow and the mark plus one. Inside the left circle stands z maps to "
       "z cubed. On the right circle the point 1 sits inside a longer highlighted arc with a counterclockwise arrow, "
       "and inside the circle stands deg f = 3.")


def arc(c, r0, d, label=None, lpos=None):
    s = np.linspace(r0 - d, r0 + d, 40)
    pts = np.stack([np.cos(s), np.sin(s)], axis=1)
    c.path(pts, color="accent", width=1.6)
    c.arrow(pts[-4], pts[-1], color="accent", width=1.6)
    if label:
        c.label(1.28 * np.array([np.cos(r0), np.sin(r0)]), label, pos="center", size="footnotesize")


@figure("g5-cell-local-degree", size=(FULL * 0.75, 1.6), panels=2, alt=ALT)
def plot(a, b):
    for c in (a, b):
        c.circle((0, 0), 1.0, color="ink", width=0.7)
        c.view(-1.5, 1.5, -1.4, 1.4)
    for k, r in enumerate(ROOTS):
        arc(a, r, DELTA, "+1")
        p = np.array([np.cos(r), np.sin(r)])
        a.point(p, f"x_{k}", pos=np.degrees(r) + 180, r=2.0)
    a.label((0, 0), r"z \mapsto z^3", pos="center", size="footnotesize")
    arc(b, 0.0, 3 * DELTA)
    b.point((1, 0), "1", pos="left", r=2.0)
    b.label((0, 0), r"\deg f = 3", pos="center", size="footnotesize")
