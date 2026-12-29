"""C17, Chapter 1, fig:csep-two-sets. The two closed sets of the opening, plane by plane.

In l^2 the subspace X has x_{2n} = 0, the subspace Y has y_{2n} = 2^{-n} y_{2n-1}, and c has c_{2n} = 2^{-n} and
c_{2n-1} = 0. In the coordinate plane (2n-1, 2n) the set X - c is the horizontal line at the height -2^{-n}, and Y is
the line through 0 with the slope 2^{-n}. The two lines meet at (-1, -2^{-n}), so a point of X - c and a point of Y can
agree in plane n only if y_{2n-1} = -1. The program checks the meeting point and the angle arctan 2^{-n} in each plane.
"""

import math

from mhb.figlib import FULL, figure

PLANES = (1, 2, 3)
X0, X1, Y0, Y1 = -1.75, 1.45, -0.72, 0.72
for n in PLANES:
    s = 2.0 ** -n
    meet = (-1.0, -s)
    assert abs(meet[1] - s * meet[0]) < 1e-15        # on the line of Y
    assert abs(meet[1] + s) < 1e-15                   # on the line X - c
    assert abs(math.atan2(s, 1) - math.atan(2.0 ** -n)) < 1e-15

ALT = ("Three panels for the coordinate planes 1 and 2, 3 and 4, 5 and 6. In each panel a horizontal axis is the "
       "subspace X, a parallel line below it is X minus c, and a line through the origin with a slope that halves "
       "from panel to panel is Y. The line Y meets the line X minus c at a marked point with first coordinate minus "
       "1 in every panel, and the angle between X and Y gets smaller. Only the first "
       "panel names the lines.")


@figure("c17-csep-two-sets", size=(FULL, 1.75), panels=3, alt=ALT)
def two_sets(*panels):
    for n, p in zip(PLANES, panels):
        s = 2.0 ** -n
        p.view(X0, X1, Y0, Y1)
        p.segment((X0, 0), (X1, 0), color="muted", width=0.5)
        p.segment((0, Y0), (0, Y1), color="muted", width=0.5)
        p.segment((X0, -s), (X1, -s), color="ink", width=0.9)
        p.segment((X0, s * X0), (X1, s * X1), color="accent", width=1.1)
        p.point((-1.0, -s), r=1.6, color="accent")
        if n == 1:                                    # the lines of the other panels are too close for labels
            p.label((X1, 0), "X", pos="above left", gap=2)
            p.label((X1, -s), "X - c", pos="below left", gap=2)
            p.label((X1, s * X1), "Y", pos="above left", color="accent", gap=2)
        p.caption = rf"coordinates ${2 * n - 1}$ and ${2 * n}$"
