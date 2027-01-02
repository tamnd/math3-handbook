"""D15, Chapter 9, fig:mcmc-threshold. The uniqueness threshold against the bound of path coupling.

The program computes lambda_c(Delta) = (Delta - 1)^(Delta - 1)/(Delta - 2)^Delta in exact fractions for Delta = 3,
..., 10 and checks the values of the table of the section: 4, 27/16, 256/243, 3125/4096, 823543/1679616 and
387420489/1073741824 for Delta = 3, 4, 5, 6, 8, 10. It checks that e/(Delta - 2) < lambda_c(Delta) and that
1/(Delta - 1) < lambda_c(Delta) for each Delta, and that the ratio lambda_c(Delta)(Delta - 2)/e decreases to 1.
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure, style

DS = range(3, 11)
LC = {d: F((d - 1) ** (d - 1), (d - 2) ** d) for d in DS}
assert [LC[d] for d in (3, 4, 5, 6, 8, 10)] == [F(4), F(27, 16), F(256, 243), F(3125, 4096), F(823543, 1679616),
                                                F(387420489, 1073741824)]
assert all(math.e / (d - 2) < LC[d] and F(1, d - 1) < LC[d] for d in DS)
RATIO = [float(LC[d]) * (d - 2) / math.e for d in DS]
assert all(a > b > 1 for a, b in zip(RATIO, RATIO[1:]))

ALT = ("A plot against Delta from 3 to 10, with the vertical axis from 0 to 4. Filled points show the uniqueness "
       "threshold: 4 at Delta = 3, 1.69 at 4, 1.05 at 5, and then down to 0.36 at 10. A dotted curve e/(Delta - 2) "
       "lies a little below these points and comes closer to them as Delta grows. Hollow points near the bottom "
       "show 1/(Delta - 1), from 0.5 at Delta = 3 to 0.11 at 10. A legend at the upper right names the three "
       "series.")


@figure("d15-mcmc-threshold", size=(0.8 * FULL, 2.4), aspect="auto", alt=ALT)
def draw(c):
    c.axes(2.5, 10.5, 0, 4.3, xlabel=r"\Delta", ylabel="", xticks=list(DS), yticks=[1, 2, 3, 4], over=0.2,
           zero="0")
    c.function(lambda x: math.e / (x - 2), 3.0, 10.4, color="series2", width=style.CURVE, dash="dotted")
    for d in DS:
        c.point((d, float(LC[d])), r=2.2, color="series1")
        c.point((d, 1 / (d - 1)), r=2.2, color="series3", hollow=True)
    lx, ly = 7.0, 3.7
    c.point((lx, ly), r=2.2, color="series1")
    c.label((lx, ly), r"\lambda_c(\Delta)", pos="right", size="footnotesize", gap=6.0)
    c.segment((lx - 0.25, ly - 0.55), (lx + 0.25, ly - 0.55), color="series2", width=style.CURVE, dash="dotted")
    c.label((lx + 0.25, ly - 0.55), r"e/(\Delta - 2)", pos="right", size="footnotesize", gap=4.0)
    c.point((lx, ly - 1.1), r=2.2, color="series3", hollow=True)
    c.label((lx, ly - 1.1), r"1/(\Delta - 1)", pos="right", size="footnotesize", gap=6.0)
