"""A3, Chapter 7, fig:sdp-dihedral-twist. A reflection turns the rotation r of the triangle into r^-1.

The corners p_1, p_2, p_3 of the triangle are numbered counterclockwise, with p_1 at the top. The rotation r sends p_k
to p_(k+1). The reflection s in the vertical line fixes p_1 and swaps p_2 and p_3. The program composes the maps, as
permutations of the corners, and checks that s r s^-1 sends p_1 to p_3 and p_3 to p_2, which is r^-1.
"""

import math

from mhb.figlib import FULL, figure

R = (1, 2, 0)                     # p_k -> p_(k+1), points 0, 1, 2
S = (0, 2, 1)                     # fixes p_1, swaps p_2 and p_3


def mul(p, q):
    return tuple(p[q[i]] for i in range(3))   # first q, then p


SRS = mul(S, mul(R, S))           # s is its own inverse
assert SRS == mul(R, R)           # r^-1 = r^2

P = [(math.cos(math.radians(90 + 120 * k)), math.sin(math.radians(90 + 120 * k))) for k in range(3)]

ALT = ("Two equilateral triangles with corners p1 at the top, p2 at the lower left and p3 at the lower right. On the "
       "left, curved arrows go counterclockwise from p1 to p2 to p3, labelled r. On the right, a dashed vertical "
       "mirror line passes through p1, and curved arrows go clockwise from p1 to p3 to p2, labelled s r s^-1 = r^-1.")


def bend(c, p, q, color):
    """An arrow from corner p to corner q, bowed away from the centre."""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    L = math.hypot(mx, my)
    m = (mx + 0.45 * mx / L, my + 0.45 * my / L)
    pts = []
    for i in range(21):
        t = 0.12 + 0.76 * i / 20
        pts.append(((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * m[0] + t * t * q[0],
                    (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * m[1] + t * t * q[1]))
    c.path(pts, color=color, width=0.9, arrow="->")


@figure("a3-sdp-dihedral-twist", size=(FULL, 2.3), panels=2, alt=ALT)
def twist(left, right):
    for c, perm_, col in ((left, R, "series1"), (right, SRS, "series2")):
        c.polygon(P, color="ink", width=0.7)
        for k in range(3):
            c.point(P[k], r=1.6)
            q = (-0.3, 1.12) if k == 0 else (1.28 * P[k][0], 1.22 * P[k][1] - 0.08)
            c.label(q, f"p_{k + 1}", pos="center", size="footnotesize")
            bend(c, P[k], P[perm_[k]], col)
    right.segment((0, -0.85), (0, 1.45), color="muted", width=0.6, dash="dashed")
    right.label((0.12, -0.85), "s", pos="right", size="footnotesize", color="muted")
    left.caption = r"$r$ turns the corners counterclockwise"
    right.caption = r"$s r s^{-1}$ turns them clockwise: it is $r^{-1}$"
