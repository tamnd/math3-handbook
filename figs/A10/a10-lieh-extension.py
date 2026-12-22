"""A10, Chapter 7, fig:lieh-extension. A section of an extension, and its failure to keep the bracket.

The line is a sketch of g and the vertical direction is M. The program checks that the point [s(x), s(y)] lies over
[x, y], and that its height above the section is the length of the arrow f(x, y).
"""

from math import sin

from mhb.figlib import FULL, figure

L, H = 9.0, 2.6
X, Y, XY = 1.6, 4.0, 7.0
F = 1.05


def s(u):
    return 1.0 + 0.35 * sin(0.9 * u)


low, high = (XY, s(XY)), (XY, s(XY) + F)
assert low[0] == high[0] == XY and abs(high[1] - low[1] - F) < 1e-12 and high[1] < H

ALT = ("A light strip over a horizontal line with the name g. A colored curve in the strip is the section s. Dashed "
       "vertical lines go up from the points x, y and [x, y] of the line. On the curve lie s(x), s(y) and s([x, y]). "
       "The point [s(x), s(y)] lies above s([x, y]), and an arrow between them has the name f(x, y).")


@figure("a10-lieh-extension", size=(FULL, 2.4), alt=ALT)
def extension(c):
    c.region([(0, 0), (L, 0), (L, H), (0, H)], color="light")
    c.segment((0, -0.9), (L, -0.9), width=0.9)
    c.curve([(L * k / 80, s(L * k / 80)) for k in range(81)], color="accent")
    for u, name in ((X, "x"), (Y, "y"), (XY, "[x, y]")):
        c.segment((u, -0.9), (u, H), color="muted", width=0.5, dash="dashed")
        c.point((u, -0.9), color="ink")
        c.label((u, -0.9), name, pos="below", size="small")
        c.point((u, s(u)), color="accent")
        t, side = (f"s({name})", "above right") if u == Y else (f"s({name})", "below right")
        c.label((u, s(u)), t, pos=side, size="small")
    c.point(high, color="ink")
    c.label(high, "[s(x), s(y)]", pos="right", size="small")
    c.arrow((XY, low[1] + 0.1), (XY, high[1] - 0.1), width=1.1)
    c.label((XY, (low[1] + high[1]) / 2), "f(x, y)", pos="left", size="small")
    c.label((L, s(L)), "s", pos="right", color="accent")
    c.label((0, -0.9), r"\mathfrak{g}", pos="left")
    c.label((0, H / 2), r"\mathfrak{e}", pos="left")
    c.arrow((-0.38, H / 2 - 0.35), (-0.38, -0.55), width=0.7)
    c.label((-0.38, 0.25), "p", pos="left", size="small")
