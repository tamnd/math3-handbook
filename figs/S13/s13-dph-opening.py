"""S13, Chapter 2, fig:dph-opening. The heights of the 30 pupils of Leo's class as a histogram with intervals of
5 cm, from 135 cm to 175 cm."""

from mhb.figlib import figure
from _s13 import bin_counts, histogram, plane
from dph_data import COUNTS5, EDGES5, HEIGHTS


@figure("s13-dph-opening", size=(4.0, 2.4), alt="A histogram of the heights of 30 pupils. The bars stand side by side on intervals of 5 cm from 135 to 175 cm, with the heights 2, 3, 7, 8, 4, 3, 2 and 1. The tallest bar is from 150 to 155 cm.")
def opening(c):
    assert len(HEIGHTS) == 30 and bin_counts(HEIGHTS, EDGES5) == COUNTS5
    P = plane(c, 135, 175, 0, 9, ux=0.085, uy=0.2, xstep=5, ystep=1, yevery=2, names=("cm", "pupils"))
    assert histogram(c, P, EDGES5, COUNTS5) == 30
