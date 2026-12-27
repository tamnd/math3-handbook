"""C7, Chapter 11, fig:sdpr-two-sat. The vector for "true", two literals, and a clause that counts more than 1.

The program checks that a is on the side of v_0 and b is not, and that the clause counts 9/8 in panel (b)."""

import math

from mhb.figlib import WIDE, figure

V0, LINE, A, B = 90, -20, 35, 190


def side(d):
    return math.sin(math.radians(d - LINE)) > 0


assert side(V0) and side(A) and not side(B)


def cos(d):
    return math.cos(math.radians(d))


COUNT = (3 + cos(60) + cos(60) - cos(120)) / 4
assert abs(COUNT - 9 / 8) < 1e-12


def at(deg, r=1.0):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


ALT = ("Two panels. (a) A circle with three arrows from its center. The arrow v_0 points up, the arrow a points up and to "
       "the right, and the arrow b points to the left and a little down. A dashed line through the center falls to the "
       "right. The half circle above the line is shaded and contains v_0 and a, but not b. (b) A circle with the arrow "
       "v_0 upwards and the arrows a and b, which are turned by 60 degrees to the left and to the right of it.")


@figure("c7-sdpr-two-sat", size=(WIDE, 2.3), panels=2, alt=ALT)
def two_sat(a, b):
    for c in (a, b):
        c.view(-1.4, 1.4, -1.2, 1.35)
    a.region([at(LINE + k) for k in range(181)], color="series1", k=0.8)
    a.circle((0, 0), 1, color="muted", width=0.5)
    a.segment(at(LINE, 1.25), at(LINE + 180, 1.25), color="ink", width=0.9, dash="dashed")
    for c, x, y in ((a, A, B), (b, 150, 30)):
        c.arrow((0, 0), at(V0), color="ink", width=1.2)
        c.label(at(V0, 1.03), "v_0", pos="above")
        c.arrow((0, 0), at(x), color="series1", width=1.2)
        c.arrow((0, 0), at(y), color="series2", width=1.2)
        c.label(at(x, 1.14), "a", pos="center")
        c.label(at(y, 1.14), "b", pos="center")
    b.circle((0, 0), 1, color="muted", width=0.5)
    b.arc((0, 0), 0.4, 30, 90, color="ink", width=0.5)
    b.arc((0, 0), 0.4, 90, 150, color="ink", width=0.5)
    b.label(at(60, 0.44), r"60^\circ", pos="above right", gap=0)
    b.label(at(120, 0.44), r"60^\circ", pos="above left", gap=0)
    b.label((0, -0.55), r"\tfrac14 \bigl(3 + \tfrac12 + \tfrac12 + \tfrac12\bigr) = \tfrac98", pos="center")
