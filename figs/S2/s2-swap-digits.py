"""S2, Chapter 1, fig:swap-digits. Two numbers with the same digits: (a) 246 is 2 hundreds, 4 tens and 6 ones; (b) 642 is 6 hundreds, 4 tens and 2 ones.

Method: blocks() of the kit for the digits of each number, at the same unit, so that the 6 flats of 642 show at once that it is far greater; the code checks both values.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import blocks, check

U = 0.09


ALT = ("Two groups of blocks side by side. (a) 246: 2 flats, 4 rods and 6 small cubes. (b) 642: 6 flats, 4 rods and "
       "2 small cubes, a much longer row.")


@figure("s2-swap-digits", size=(FULL, 1.25), panels=2, ratios=(0.75, 1.25), alt=ALT)
def swap(a, b):
    for p, n in ((a, 246), (b, 642)):
        kid(p)
        h, t, o = n // 100, n // 10 % 10, n % 10
        check(str(n), 100 * h + 10 * t + o, n)
        blocks(p, h, t, o, u=U, gap=0.2)
        p.caption = str(n)
