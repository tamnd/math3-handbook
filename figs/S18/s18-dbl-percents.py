"""S18, Chapter 1, fig:dbl-percents (02-dbl-growth-factor.md).

Bars 100 * 1.1^n for n = 0..3 and a dashed line at 130. One unit of height stands for 20.
"""
from mhb.figlib import figure

U = 20
vals = [100 * 1.1 ** n for n in range(4)]
assert [round(v, 1) for v in vals] == [100.0, 110.0, 121.0, 133.1]


@figure("s18-dbl-percents", size=(3.6, 2.6), alt="Four bars for the years 0 to 3, with heights 100, 110, 121 and 133.1. A dashed line at height 130 lies a little below the top of the last bar.")
def percents(c):
    c.axes(0, 4.8, 0, 7.4, xlabel=r"\text{year}", ylabel="", xticks=[1, 2, 3, 4], xticklabels=["0", "1", "2", "3"], yticks=[1, 2, 3, 4, 5, 6, 7],
           yticklabels=["20", "40", "60", "80", "100", "120", "140"], halo=True)
    for n, v in enumerate(vals):
        h, n = v / U, n + 1
        c.region([(n - 0.4, 0), (n + 0.4, 0), (n + 0.4, h), (n - 0.4, h)], color="series1", k=0.6, edge="series1")
        c.label((n, h - 0.6), f"{v:.1f}".replace(".0", ""), pos="center", size="footnotesize")
    c.segment((0, 130 / U), (4.6, 130 / U), color="series2", dash="dashed")
    c.label((4.6, 130 / U), "130", pos="right", size="footnotesize", color="series2")
