"""C5, Chapter 2, fig:linm-quantile. The regression quantile lines of fuel economy on weight for tau = 0.1, 0.5 and
0.9, for the 392 cars, found as the best of all lines through two cars (thm:linm-quantile-lp). The program checks
the lines 35.95 - 5.825 w, 44.10 - 7.105 w and 55.46 - 8.858 w (w in thousands of pounds), that each optimum is
unique, that 38, 195 and 352 cars lie below the three lines, and the gaps 13.4 mpg at 2000 lb and 4.3 mpg at
5000 lb between the top and the lowest line."""

import numpy as np

from _linm import cars, quantile_line
from mhb.figlib import WIDE, figure

MPG, W, HP, ORG, NAME = cars()
WK = W / 1000
TAUS = (0.1, 0.5, 0.9)
LINES = {t: quantile_line(WK, MPG, t) for t in TAUS}
assert [(round(a, 2), round(b, 3)) for a, b, _, _ in LINES.values()] == [(35.95, -5.825), (44.10, -7.105),
                                                                        (55.46, -8.858)]
assert all(k == 1 for _, _, _, k in LINES.values())
BELOW = [int(np.sum(MPG < a + b * WK - 1e-9)) for a, b, _, _ in LINES.values()]
assert BELOW == [38, 195, 352]
assert [round(a + 2 * b - (LINES[0.1][0] + 2 * LINES[0.1][1]), 1) for a, b, _, _ in LINES.values()] == [0, 5.6,
                                                                                                    13.4]
assert [round(a + 5 * b - (LINES[0.1][0] + 5 * LINES[0.1][1]), 1) for a, b, _, _ in LINES.values()] == [0, 1.8,
                                                                                                    4.3]

ALT = ("A scatter plot of fuel economy against weight for 392 cars, with three falling lines. The lowest line, for "
       "tau = 0.1, has 38 cars below it; the middle line, for tau = 0.5, has 195; the top line, for tau = 0.9, "
       "has 352. The lines spread apart for light cars and come together for heavy cars: at 2000 pounds the top "
       "line is 13.4 miles per gallon above the lowest, and at 5000 pounds only 4.3.")


@figure("c5-linm-quantile", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def quantile(c):
    c.axes(1.4, 5.4, 0, 50, xlabel=r"\text{weight (1000 lb)}", ylabel=r"\text{mpg}",
           xticks=[2, 3, 4, 5], yticks=[10, 20, 30, 40], origin=(1.4, 0), zero="", over=0.15)
    for w, y in zip(WK, MPG):
        c.point((w, y), color="muted", r=0.9)
    for k, t in enumerate(TAUS):
        a, b, _, _ = LINES[t]
        c.curve([(1.5, a + 1.5 * b), (5.25, a + 5.25 * b)], color=f"series{k + 1}", width=1.1)
        c.label((5.27, a + 5.25 * b + 2.2 * (k - 1)), rf"\tau = {t}", pos="right", color=f"series{k + 1}",
                size="footnotesize")
