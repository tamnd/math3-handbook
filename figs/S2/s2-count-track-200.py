"""S2, Chapter 2, fig:count-track-200. A number track from 194 to 206; the square of 200 is tinted.

Method: number_track() of the school kit from 194 to 206 with 200 marked; the code checks that the track has 13 squares.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid, number_track

from s2kit import check


ALT = ("A number track of 13 squares in a row, from 194 to 206. The square of 200 is shaded.")


@figure("s2-count-track-200", size=(FULL, 0.62), alt=ALT)
def track(c):
    kid(c)
    sq = number_track(c, 194, 206, cell=0.98, marked={200}, size="normalsize")
    check("squares", len(sq), 13)
