"""S18, Chapter 5, fig:cmpd-savings (04-cmpd-saving.md).

1000 at the end of each year at 5 % for 20 years: S_n = 1000(1.05^n - 1)/0.05, split into deposits 1000n and
interest. One unit of height stands for 2000.
"""
from mhb.figlib import FULL, figure

U = 2000
S = {n: 1000 * (1.05 ** n - 1) / 0.05 for n in range(1, 21)}
assert round(S[10], 2) == 12577.89 and round(S[20], 2) == 33065.95 and round(S[20] - 20000, 2) == 13065.95


@figure("s18-cmpd-savings", size=(FULL * 0.9, 2.7), alt="Twenty stacked bars for the years 1 to 20. The light lower part of each bar is the deposits, which grow by 1000 each year to 20000. The dark upper part is the interest, which grows faster and reaches 13065.95 in year 20.")
def savings(c):
    c.axes(0, 21, 0, 17.5, xlabel=r"\text{year}", ylabel="", xticks=[5, 10, 15, 20], yticks=[5, 10, 15],
           yticklabels=["10000", "20000", "30000"])
    for n in range(1, 21):
        d, s = 1000 * n / U, S[n] / U
        c.region([(n - 0.38, 0), (n + 0.38, 0), (n + 0.38, d), (n - 0.38, d)], color="series2", k=0.8, edge="series2")
        c.region([(n - 0.38, d), (n + 0.38, d), (n + 0.38, s), (n - 0.38, s)], color="series1", k=0.35, edge="series1")
    c.label((20, S[20] / U), "33065.95", pos="above", size="footnotesize")
    c.label((3, 12), r"\text{interest}", pos="right", color="series1", size="footnotesize")
    c.label((3, 10.5), r"\text{deposits}", pos="right", color="series2", size="footnotesize")
    c.region([(2.3, 11.7), (2.8, 11.7), (2.8, 12.3), (2.3, 12.3)], color="series1", k=0.35, edge="series1")
    c.region([(2.3, 10.2), (2.8, 10.2), (2.8, 10.8), (2.3, 10.8)], color="series2", k=0.8, edge="series2")
