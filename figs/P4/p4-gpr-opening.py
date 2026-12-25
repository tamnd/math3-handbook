"""P4, Chapter 9, fig:gpr-opening. The monthly means at Mauna Loa, March 1958 to December 2025, in ppm.

The values are read from examples/P4/data/co2_mm_mlo.txt. The program checks the numbers that the text quotes: the
number of months, the first and the last value, and the highest and the lowest value of 2025.
"""

from _gpr import pts, record
from mhb.figlib import FULL, figure

YEAR, T, V = record()
assert len(V) == 814 and (V[0], V[-1]) == (315.71, 427.49) and int((YEAR <= 2015).sum()) == 694
assert (V[YEAR == 2025].max(), V[YEAR == 2025].min()) == (430.51, 424.37)

ALT = ("A curve of monthly values from 1958 to 2025. It rises from about 316 to 427 ppm, and more steeply in the later "
       "years. A small wave with one period in each year lies on the rise. A dashed upright line marks the end of 2015.")


@figure("p4-gpr-opening", size=(FULL, 2.3), aspect="auto", alt=ALT)
def opening(c):
    c.axes(1956, 2028, 305, 435, xlabel=r"\text{year}", ylabel=r"\text{ppm}", xticks=[1960, 1980, 2000, 2020],
           yticks=[320, 360, 400], over=2, origin=(1956, 305), zero="")
    c.segment((2016, 305), (2016, 432), color="muted", width=0.7, dash="dashed")
    c.curve(pts(T, V), color="accent", width=0.7)
