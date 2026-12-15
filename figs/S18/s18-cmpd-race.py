"""S18, Chapter 5, fig:cmpd-race (01-cmpd-yearly.md).

1000 at 6 % for 30 years: simple 1000(1 + 0.06t) and compound 1000 * 1.06^t, with the gap shaded.
One unit of height stands for 1000.
"""
from mhb.figlib import FULL, figure

U = 1000
comp = [1000 * 1.06 ** t for t in range(31)]
simp = [1000 * (1 + 0.06 * t) for t in range(31)]
assert round(simp[30], 2) == 2800 and round(comp[30], 2) == 5743.49 and round(comp[30] - simp[30], 2) == 2943.49


@figure("s18-cmpd-race", size=(FULL * 0.85, 2.7), alt="A straight line for simple interest rises from 1000 to 2800 in 30 years. Points for compound interest start on the line, bend upwards and reach 5743.49. The shaded gap between them grows each year and is 2943.49 at year 30.")
def race(c):
    c.axes(0, 31.5, 0, 6.3, xlabel="t", ylabel="", xticks=[5, 10, 15, 20, 25, 30], yticks=[1, 2, 3, 4, 5, 6],
           yticklabels=["1000", "2000", "3000", "4000", "5000", "6000"])
    gap = [(t, comp[t] / U) for t in range(31)] + [(t, simp[t] / U) for t in range(30, -1, -1)]
    c.region(gap, color="series1", k=0.85)
    c.function(lambda t: (1 + 0.06 * t), 0, 30, color="series2")
    c.points([(t, comp[t] / U) for t in range(31)], color="series1")
    c.label((30, simp[30] / U), "2800", pos="below right", size="footnotesize", color="series2")
    c.label((30, comp[30] / U), "5743.49", pos="above left", size="footnotesize", color="series1")
    c.brace((30.4, comp[30] / U), (30.4, simp[30] / U), "2943.49", size="footnotesize")
    c.label((14, 1.6), r"\text{simple}", pos="below right", color="series2")
    c.label((22, comp[22] / U), r"\text{compound}", pos="above left", color="series1")
