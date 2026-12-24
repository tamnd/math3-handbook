r"""G17, Chapter 10, fig:mcgs-braid.

The torus with one hole as the unit square with opposite sides glued and with the hole at the corners. u goes up, v to the right.
The classes are computed with the matrices T_a = (1 1; 0 1) and T_b = (1 0; -1 1) in the basis a, b.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

TA, TB = np.array([[1, 1], [0, 1]]), np.array([[1, 0], [-1, 1]])
A = np.array([1, 0])
FIRST, SECOND = TB @ A, TA @ TB @ A
assert tuple(FIRST) == (1, -1) and tuple(SECOND) == (0, -1)
R = 0.17

ALT = ("Three squares with a quarter circle cut off at each corner. First: a vertical arrow a pointing up and a horizontal arrow b "
       "pointing to the right. Second: two pieces of a line of slope minus one, pointing up to the left. Third: a horizontal arrow "
       "pointing to the left.")


def square(c):
    pts = []
    for cx, cy, a0 in ((0, 0, 90), (0, 1, 0), (1, 1, -90), (1, 0, 180)):
        pts += [(cx + R * math.cos(math.radians(a0 - 90 * i / 20)), cy + R * math.sin(math.radians(a0 - 90 * i / 20)))
                for i in range(21)]
    c.path(pts, color=None, closed=True, fill=tint("ink", 0.93))
    for k in range(4):
        c.path(pts[21 * k:21 * (k + 1)], color="ink", width=1.1)
        c.path([pts[21 * k + 20], pts[(21 * k + 21) % 84]], color="muted", width=0.8)


def line(c, p, q, color, at=0.6):
    """The segment from p to q with an arrow head at the fraction `at` of the way."""
    p, q = np.array(p, float), np.array(q, float)
    c.path([p, q], color=color, width=1.3)
    c.path([p + (at - 0.2) * (q - p), p + at * (q - p)], color=color, width=1.3, arrow="->")


@figure("g17-mcgs-braid", size=(FULL, 1.9), panels=3, share=True, alt=ALT)
def braid(l, m, r):
    for c in (l, m, r):
        c.view(-0.1, 1.1, -0.1, 1.1)
        square(c)
    line(l, (0.5, 0), (0.5, 1), "accent", 0.85)
    line(l, (0, 0.5), (1, 0.5), "ink", 0.85)
    l.label((0.5, 0.75), "a", pos="left", color="accent")
    l.label((0.75, 0.5), "b", pos="below")
    # the class a - b goes up by 1 while it goes to the left by 1
    line(m, (0.5, 0), (0, 0.5), "accent")
    line(m, (1, 0.5), (0.5, 1), "accent")
    m.label((0.75, 0.75), "T_b(a)", pos="below left", color="accent")
    line(r, (1, 0.5), (0, 0.5), "accent", 0.85)
    r.label((0.5, 0.5), "T_aT_b(a)", pos="above", color="accent")
