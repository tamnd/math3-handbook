"""F12, Chapter 2, fig:meso-frustum. The frustum of problem 14 of the Moscow papyrus: bottom side a = 4, top side
b = 2 and height h = 6, as in Touraeff (1917), p. 101. The side faces, extended, meet at the apex of a pyramid of height
H = ah/(a - b) = 12. The drawing is an oblique view: (x, y, z) goes to (x + 0.45 y, z/2 + 0.3 y). The program checks H
and the volume 56 of the papyrus."""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

A, B, H_ = 4, 2, 6
APEX = Fraction(A * H_, A - B)
assert APEX == 12
assert Fraction(H_, 3) * (A * A + A * B + B * B) == 56
assert Fraction(A * A * APEX - B * B * (APEX - H_), 3) == 56


def P(x, y, z):
    return (x + 0.45 * y, z / 2 + 0.3 * y)


def square(s, z):
    h = s / 2
    return [P(-h, -h, z), P(h, -h, z), P(h, h, z), P(-h, h, z)]


ALT = ("An oblique view of a frustum of a pyramid with a square bottom of side a and a square top of side b. Dashed "
       "lines continue the four slanted edges up to a common apex. A vertical dashed line from the center of the "
       "bottom marks the height h of the frustum, and a brace at the right marks the height H of the whole pyramid.")


@figure("f12-meso-frustum", size=(2.8, 3.4), aspect="equal", alt=ALT)
def draw(c):
    bot, top = square(A, 0), square(B, H_)
    apex = P(0, 0, APEX)
    # front edges are solid; the back corner (index 3) is hidden
    for i in range(4):
        j = (i + 1) % 4
        hidden = 3 in (i, j)
        c.segment(bot[i], bot[j], color="ink", width=style.CONSTR if hidden else style.VECTOR,
                  dash="dashed" if hidden else "solid")
        c.segment(top[i], top[j], color="ink", width=style.VECTOR)
        c.segment(bot[i], top[i], color="ink", width=style.CONSTR if i == 3 else style.VECTOR,
                  dash="dashed" if i == 3 else "solid")
        c.segment(top[i], apex, color="muted", width=style.CONSTR, dash="dashed")
    c.segment(P(0, 0, 0), P(0, 0, H_), color="accent", width=style.VECTOR, dash="dashed")
    c.label(P(0, 0, H_ / 2), "h", pos="left", color="accent")
    c.label(((bot[0][0] + bot[1][0]) / 2, bot[0][1]), "a", pos="below")
    c.label(((top[2][0] + top[3][0]) / 2, top[2][1]), "b", pos="above left")
    c.point(apex)
    x = bot[2][0] + 0.5
    c.brace((x, APEX / 2), (x, 0), "H", amplitude=5)
