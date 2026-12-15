"""S18, Chapter 5, fig:cmpd-card (03-cmpd-effective.md).

A debt of 1000 at 2 % a month: points 1000 * 1.02^m for m = 0..24, and the dashed line 1000(1 + 0.02m).
One unit of height stands for 100 above 1000.
"""
from mhb.figlib import FULL, figure

U = 100
D = [1000 * 1.02 ** m for m in range(25)]
assert round(D[24]) == 1608 and round(1000 * (1 + 0.02 * 24)) == 1480 and round(D[12] / 1000 - 1, 3) == 0.268


@figure("s18-cmpd-card", size=(FULL * 0.85, 2.6), alt="Points for a card debt rise from 1000 to about 1608 in 24 months, bending upwards. A dashed straight line for simple interest rises from 1000 to 1480. The points lie above the line after the first months.")
def card(c):
    c.axes(0, 25, 0, 6.8, xlabel=r"\text{month}", ylabel="", xticks=[6, 12, 18, 24], yticks=[0, 2, 4, 6],
           yticklabels=["1000", "1200", "1400", "1600"], zero="")
    c.segment((0, 0), (24, 4.8), color="series2", dash="dashed")
    c.points([(m, (D[m] - 1000) / U) for m in range(25)], color="series1")
    c.label((24, (D[24] - 1000) / U), "1608", pos="right", size="footnotesize", color="series1")
    c.label((24, 4.8), "1480", pos="right", size="footnotesize", color="series2")
