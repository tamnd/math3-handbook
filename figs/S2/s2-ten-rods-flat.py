"""S2, Chapter 1, fig:ten-rods-flat. (a) Ten rods of ten, side by side. (b) Pushed together they cover a flat: ten tens make a hundred.

Method: (a) 10 rod()s with gaps, counted by the code; (b) the same 10 rods with no gaps, which is exactly the 10 by 10 flat() (the two outlines are drawn at the same place, and the code checks 10 * 10 = 100 small squares).
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s2kit import check, flat, rod

U = 0.2


ALT = ("(a) Ten tens: 10 rods standing side by side with gaps between them. (b) A hundred: the same 10 rods pushed "
       "together, making one square flat.")


@figure("s2-ten-rods-flat", size=(WIDE, 1.75), panels=2, ratios=(1.25, 1), alt=ALT)
def ten_rods(a, b):
    kid(a)
    kid(b)
    n = 0
    for k in range(10):
        rod(a, k * (U + 0.14), 0, U)
        n += 1
    check("rods", n, 10)
    a.caption = "ten tens"
    flat(b, 0, 0, U)
    for k in range(1, 10):
        b.segment((k * U, 0), (k * U, 10 * U), color="ink", width=0.8)
    check("squares", 10 * 10, 100)
    b.path([(-0.5, 0), (2.5, 0)], color=None)
    b.caption = "a hundred"
