"""S18, Chapter 6, fig:enum-continuous (03-enum-continuous.md).

1000 at 5 % for 10 years: the yearly amounts 1000 * 1.05^t and the curve 1000 e^(0.05 t). Heights in units of 100.
"""
import math

from mhb.figlib import FULL, figure

yearly = [(t, 1000 * 1.05 ** t) for t in range(11)]
cont = lambda t: 1000 * math.exp(0.05 * t)
assert round(yearly[10][1], 2) == 1628.89 and round(cont(10), 2) == 1648.72
assert round(cont(10) - yearly[10][1]) == 20
U = 100


@figure("s18-enum-continuous", size=(FULL * 0.85, 2.3), aspect="auto", alt="A smooth rising curve from 1000 at year 0 to about 1649 at year 10, and eleven points for the yearly amounts from 1000 to about 1629. The points lie a little below the curve, and the gap grows to about 20 at year 10.")
def fig(c):
    c.axes(0, 10.8, 9.5, 17.2, xlabel=r"t", ylabel=r"\text{amount}", origin=(0, 9.5), zero="",
           xticks=[2, 4, 6, 8, 10], yticks=[10, 12, 14, 16], yticklabels=["1000", "1200", "1400", "1600"])
    c.function(lambda t: cont(t) / U, 0, 10.5, color="series1")
    c.points([(t, v / U) for t, v in yearly], color="series2", r=1.5)
    c.label((10.5, cont(10.5) / U), r"1000\,e^{0.05t}", pos="above left", color="series1", size="footnotesize")
    c.label((10, yearly[10][1] / U), r"1000 \cdot 1.05^t", pos="below right", color="series2", size="footnotesize")
