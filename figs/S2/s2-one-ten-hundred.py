"""S2, Chapter 1, fig:one-ten-hundred. Base ten blocks: a small cube is one, a rod of ten cubes is ten, and a flat of ten rods is a hundred.

Method: cube(), rod() and flat() of the kit at the same unit, so the rod is 10 cubes long and the flat is 10 rods wide; the value under each comes from the count of its small squares.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s2kit import cube, flat, rod

U = 0.2


ALT = ("Three blocks side by side, drawn to the same scale. (a) 1: a single small cube. (b) 10: a rod of 10 small "
       "squares. (c) 100: a flat square of 10 by 10 small squares.")


@figure("s2-one-ten-hundred", size=(WIDE, 1.75), panels=3, ratios=(0.6, 0.6, 1.4), alt=ALT)
def one_ten_hundred(a, b, c):
    for p in (a, b, c):
        kid(p)
    cube(a, 0, 0, U)
    a.path([(-0.6, 0), (0.8, 0)], color=None)
    a.caption = str(1)
    rod(b, 0, 0, U)
    b.path([(-0.6, 0), (0.8, 0)], color=None)
    b.caption = str(10)
    flat(c, 0, 0, U)
    c.caption = str(10 * 10)
