"""P6, Chapter 10, fig:hjb-viscosity. Test functions at a corner.

(a) w = 1 - |x| on [-1, 1] (thick) with the test functions 1 + p x + x^2 for p = -0.5, 0, 0.75 (thin), which touch
w from above at 0. (b) w = |x| - 1 (thick) with the test function -1 - x^2 (thin), which touches it from below at 0.
The program checks the touching on a grid.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _hjb import curve

XS = np.linspace(-1, 1, 2001)
SLOPES = (-0.5, 0.0, 0.75)
for p in SLOPES:
    assert (1 + p * XS + XS ** 2 - (1 - np.abs(XS))).min() >= -1e-12 and abs(p) <= 1
assert ((np.abs(XS) - 1) - (-1 - XS ** 2)).min() >= -1e-12

ALT = ("Two panels over x from -1 to 1. The first one shows a thick tent that rises from 0 at -1 to a peak 1 at 0 "
       "and falls to 0 at 1, and three thin upward parabolas that pass through the peak with different tilts and stay "
       "above the tent. The second one shows a thick V that falls from 0 at -1 to its lowest point -1 at 0 and rises "
       "to 0 at 1, and a thin downward parabola through the lowest point that stays below the V.")


@figure("p6-hjb-viscosity", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def viscosity(a, b):
    a.axes(-1, 1, 0, 2.8, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[1, 2], over=0.15, origin=(0, 0), zero="0",
           halo=("y1",))
    for p, color in zip(SLOPES, ("series1", "series2", "series3")):
        a.curve(curve(lambda x: 1 + p * x + x * x, -1, 1), color=color, width=0.45)
    a.path([(-1, 0), (0, 1), (1, 0)], color="ink", width=1.2)
    b.axes(-1, 1, -2.2, 0.3, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[-2, -1], over=0.15, origin=(0, 0),
           zero="0", halo=("y-1",))
    b.curve(curve(lambda x: -1 - x * x, -1, 1), color="series1", width=0.45)
    b.path([(-1, 0), (0, -1), (1, 0)], color="ink", width=1.2)
