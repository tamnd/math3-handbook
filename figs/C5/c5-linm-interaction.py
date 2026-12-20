"""C5, Chapter 2, fig:linm-interaction. Fuel economy against weight for the cars of the three regions of origin
(codes 1, 2, 3 of the file: the USA, Europe and Japan), each with its own least squares line over its own range of
weight. These are the fitted values of the model with region indicators, weight and their products
(prop:linm-interaction). The program checks the counts 245, 68 and 79 and the lines 43.15 - 6.854 w,
44.27 - 6.850 w and 54.26 - 10.72 w, with w in thousands of pounds."""

import numpy as np

from _linm import cars, design, fit
from mhb.figlib import WIDE, figure

MPG, W, HP, ORG, NAME = cars()
WK = W / 1000
LINES = {}
for o in (1, 2, 3):
    s = ORG == o
    b, _ = fit(design(WK[s]), MPG[s])
    LINES[o] = (b, WK[s].min(), WK[s].max(), int(s.sum()))
assert [LINES[o][3] for o in (1, 2, 3)] == [245, 68, 79]
assert [(round(LINES[o][0][0], 2), round(LINES[o][0][1], 3)) for o in (1, 2)] == [(43.15, -6.854), (44.27, -6.850)]
assert (round(LINES[3][0][0], 2), round(LINES[3][0][1], 2)) == (54.26, -10.72)
assert [(LINES[o][1], LINES[o][2]) for o in (1, 2, 3)] == [(1.8, 5.14), (1.825, 3.82), (1.613, 2.93)]

ALT = ("A scatter plot of fuel economy against weight, with the cars in three colours by region and a line for "
       "each region over its range of weight. The line of the 245 cars from the USA runs from 1800 to 5140 "
       "pounds with slope -6.85 miles per gallon per 1000 pounds. The line of the 68 European cars, from 1825 to "
       "3820 pounds, has nearly the same slope and lies about 1.1 above it. The line of the 79 Japanese cars, "
       "from 1613 to 2930 pounds, is steeper, with slope -10.7, and lies highest at the light end.")


@figure("c5-linm-interaction", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def interaction(c):
    c.axes(1.4, 5.4, 5, 50, xlabel=r"\text{weight (1000 lb)}", ylabel=r"\text{mpg}",
           xticks=[2, 3, 4, 5], yticks=[10, 20, 30, 40], origin=(1.4, 5), zero="", over=0.15)
    for o in (1, 2, 3):
        s = ORG == o
        for w, y in zip(WK[s], MPG[s]):
            c.point((w, y), color=f"series{o}", r=0.8, hollow=o == 2)
    for o, text in ((1, "USA"), (2, "Europe"), (3, "Japan")):
        b, lo, hi, _ = LINES[o]
        c.curve([(lo, b[0] + b[1] * lo), (hi, b[0] + b[1] * hi)], color=f"series{o}", width=1.1)
        c.text((4.3, 46 - 4 * (o - 1)), text, pos="right", color=f"series{o}", size="footnotesize")
