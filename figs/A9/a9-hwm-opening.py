"""A9, Chapter 11, fig:hwm-opening. The weights of C^3 and of its dual for sl_3, as the corners of two opposite triangles.

The functions eps_1, eps_2, eps_3 are drawn as unit vectors at angles of 120 degrees. The program finds the weights of the
basis vectors that E_12, E_23 and E_13 kill, and checks that they are eps_1 and -eps_3.
"""

import math

from mhb.figlib import FULL, figure, tint

EPS = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in (30, 150, 270)]
assert all(abs(sum(e[k] for e in EPS)) < 1e-12 for k in (0, 1))
RAISING = ((0, 1), (1, 2), (0, 2))
# E_ij e_k = e_i if j = k, and E_ij e_k^* = -e_j^* if i = k; otherwise 0.
HIGH = [k for k in range(3) if all(j != k for i, j in RAISING)]
HIGH_DUAL = [k for k in range(3) if all(i != k for i, j in RAISING)]
assert (HIGH, HIGH_DUAL) == ([0], [2])

ALT = ("Two triangles side by side, each with its center marked 0. The left triangle has the corners eps_1 at the upper "
       "right, eps_2 at the upper left and eps_3 at the bottom, with the vectors e_1, e_2, e_3. The right triangle is "
       "opposite, with the corners -eps_3 at the top, -eps_2 at the lower right and -eps_1 at the lower left, and the "
       "dual basis vectors. A ring marks eps_1 on the left and -eps_3 on the right.")


def triangle(c, x0, sign, high, star, title):
    pts = [(x0 + sign * e[0], sign * e[1]) for e in EPS]
    c.polygon(pts, fill=tint("accent", 0.88), color="accent", width=0.8)
    c.point((x0, 0), r=1.4, color="muted")
    c.label((x0, 0), "0", pos="right", size="footnotesize", color="muted")
    for k, p in enumerate(pts):
        c.point(p, r=2.4, color="ink")
        if k == high:
            c.circle(p, 0.13, color="accent", width=1.1)
        name = rf"{'-' if sign < 0 else ''}\varepsilon_{k + 1}"
        vec = rf"e_{k + 1}^*" if star else rf"e_{k + 1}"
        side = "above" if abs(p[0] - x0) < 1e-9 and p[1] > 0 else "below" if abs(p[0] - x0) < 1e-9 else \
            "right" if p[0] > x0 else "left"
        c.label(p, rf"{name}:\ {vec}", pos=side, size="footnotesize", gap=8)
    c.text((x0, -1.72), title, size="footnotesize")


@figure("a9-hwm-opening", size=(FULL, 2.6), alt=ALT)
def opening(c):
    triangle(c, 0.0, 1, HIGH[0], False, r"$\mathbb{C}^3$")
    triangle(c, 4.2, -1, HIGH_DUAL[0], True, r"the dual of $\mathbb{C}^3$")
