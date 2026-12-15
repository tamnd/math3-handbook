"""S18, Chapter 1, fig:dbl-medicine (03-dbl-halving.md).

Points (n, 200 * 0.7^n) for n = 0..8 and a dashed level at 20 mg. One unit of height stands for 25 mg.
"""
from mhb.figlib import FULL, figure

U = 25
vals = [200 * 0.7 ** n for n in range(9)]
assert vals[6] > 20 > vals[7]
assert round(vals[1]) == 140 and round(vals[2]) == 98


@figure("s18-dbl-medicine", size=(FULL * 0.8, 2.4), alt="Nine points for the hours 0 to 8. They start at 200 mg and fall towards the time axis: 140, 98, about 69, 48, 34, 24, 16 and 12. A dashed line at 20 mg lies between the points for 6 and 7 hours.")
def medicine(c):
    c.axes(0, 8.7, 0, 8.6, xlabel=r"\text{hours}", ylabel=r"\text{mg}", xticks=list(range(9)), yticks=[2, 4, 6, 8],
           yticklabels=["50", "100", "150", "200"])
    c.segment((0, 20 / U), (8.5, 20 / U), color="series2", dash="dashed")
    c.label((8.5, 20 / U), "20", pos="above", size="footnotesize", color="series2")
    c.points([(n, v / U) for n, v in enumerate(vals)], color="series1")
