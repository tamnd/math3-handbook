"""S2, Chapter 2, fig:count-thousand. (a) Ten flats, one on top of the other; (b) the big cube of a thousand.

Method: slab() of s2count ten times, each one flat higher than the last, with a small gap so that each flat shows; the code counts them. big_cube() of s2count at the same unit, so the big cube is as wide and as deep as a flat, and as high as ten flats.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s2count import big_cube, box_width, slab
from s2kit import check

U = 0.16
GAP = 0.04
WIDTH = box_width(10 * U, 10 * U)


ALT = ("(a) Ten flats stacked one on top of the other, drawn in 3D. (b) A big cube of a thousand, as wide and deep "
       "as one flat and as tall as the stack of ten.")


@figure("s2-count-thousand", size=(WIDE, 2.0), panels=2, alt=ALT)
def thousand(a, b):
    kid(a)
    kid(b)
    n = 0
    for k in range(10):
        slab(a, 0, k * (U + GAP), U, grid=(k == 9))
        n += 1
    check("flats", n, 10)
    a.path([(0, 0), (WIDTH, 0)], color=None)
    a.caption = "ten flats"
    big_cube(b, 0, 0, U)
    b.path([(0, 0), (WIDTH, 0)], color=None)
    b.caption = "a thousand"
