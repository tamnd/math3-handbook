"""A3, Chapter 3, fig:hom-conjugation. Conjugating a reflection of a hexagon by a rotation turns its axis.

The corners p_1, ..., p_6 of a regular hexagon sit at the angles 0, 60, ..., 300 degrees. The turn r by 60 degrees and
the reflection s in the axis through p_1 act on the corner numbers. The program checks that r s r^(-1) is the
reflection r^2 s, whose axis goes through p_2: the axis of s turned by r.
"""

import math

from mhb.figlib import HALF, figure

n = 6
E = tuple(range(n))
R = tuple((i + 1) % n for i in range(n))
S = tuple((-i) % n for i in range(n))


def mul(p, q):
    return tuple(p[q[i]] for i in range(n))


def inv(p):
    return tuple(p.index(i) for i in range(n))


CONJ = mul(mul(R, S), inv(R))
assert CONJ == mul(mul(R, R), S)
assert CONJ[1] == 1 and CONJ[4] == 4 and CONJ[0] == 2                 # fixes p_2 and p_5, so its axis is p_2 p_5

ALT = ("A regular hexagon with corners numbered 1 to 6 counterclockwise from the right. A dashed blue line through "
       "corners 1 and 4 is the axis of s. A dashed orange line through corners 2 and 5 is the axis of r s r inverse. "
       "A curved arrow labelled r turns from the first axis to the second.")


def corner(k, rad=1.0):
    t = math.radians(60 * k)
    return (rad * math.cos(t), rad * math.sin(t))


@figure("a3-hom-conjugation", size=(HALF + 0.4, 2.5), alt=ALT)
def conj(c):
    c.path([corner(k) for k in range(n)], closed=True, color="ink", width=1.0, fill="light")
    for k in range(n):
        c.point(corner(k), color="ink", r=1.6)
        shift = {0: 28, 3: 28, 1: -35, 4: -35}.get(k, 0)                         # move off the two axes
        c.label(corner(k), str(k + 1), pos=60 * k + shift, size="footnotesize", gap=4)
    c.segment(corner(0, 1.35), corner(3, 1.35), color="series1", width=1.2, dash="dashed")
    c.segment(corner(1, 1.35), corner(4, 1.35), color="series2", width=1.2, dash="dashed")
    c.label(corner(3, 1.35), "s", pos="left", size="footnotesize", color="series1")
    c.label(corner(4, 1.35), r"rsr^{-1}", pos="below", size="footnotesize", color="series2")
    c.arc((0, 0), 0.55, 5, 55, color="ink", width=0.8, arrow="->")
    c.label(corner(0.5, 0.55), "r", pos="right", size="footnotesize", gap=3)
