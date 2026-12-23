"""S2, Chapter 1, fig:chart-246. 246 in a place value chart: 2 hundreds, 4 tens and 6 ones, with the digits 2, 4 and 6 under their columns.

Method: place_chart() of the kit with the counts (2, 4, 6) from the digits of 246; the code checks 100 * 2 + 10 * 4 + 6 = 246.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s2kit import check, place_chart

N = 246


ALT = ("A place value chart with three columns, hundreds, tens and ones. The hundreds hold 2 flats, the tens hold 4 "
       "rods and the ones hold 6 small cubes, with the digits 2, 4 and 6 under the columns.")


@figure("s2-chart-246", size=(WIDE, 2.0), alt=ALT)
def chart(c):
    kid(c)
    h, t, o = N // 100, N // 10 % 10, N % 10
    check("value", 100 * h + 10 * t + o, 246)
    place_chart(c, h, t, o, colw=(2.8, 2.0, 1.6), h=2.2)
