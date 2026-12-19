"""S17, Chapter 8, fig:rft-powers (02-rft-factor.md).

(a) y = x^n - 1 for n = 2, 3, 4, 5: all are 0 at x = 1, so x - 1 is a factor.
(b) y = x^n + 1 for n = 2, 3, 4, 5: the value at -1 is 0 for odd n and 2 for even n.
"""
from mhb.figlib import FULL, figure

cols = {2: "series1", 3: "series2", 4: "series3", 5: "series4"}
for n in cols:
    assert 1**n - 1 == 0
    assert (-1) ** n + 1 == (0 if n % 2 else 2)


@figure("s17-rft-powers", size=(FULL, 2.6), panels=2, aspect="auto", share=False, alt="Two panels. On the left, the graphs of x to the n minus 1 for n from 2 to 5 all pass through the marked point (1, 0). On the right, the graphs of x to the n plus 1: for n equals 3 and 5 they pass through the marked point (minus 1, 0), and for n equals 2 and 4 they stay above the x-axis.")
def powers(a, b):
    # the curves meet at the ticks (1, 0) and (0, -1) in (a), (-1, 0) and (0, 1) in (b): the tick labels go where
    # no curve passes, and the label on the y-axis where all the curves meet is left out
    a.axes(-1.5, 1.5, -2.5, 2.5, xticks=[-1, 1], yticks=[-2, -1, 1, 2], grid=True, xticklabels=["", ""],
           yticklabels=["-2", "", "1", "2"])
    a.label((-1, 0), "-1", pos="below left", size="footnotesize", gap=2.6)
    a.label((1, 0), "1", pos="above left", size="footnotesize", gap=2.6)
    b.axes(-1.5, 1.5, -1.5, 3.5, xticks=[-1, 1], yticks=[-1, 1, 2, 3], grid=True, xticklabels=["", "1"],
           yticklabels=["-1", "", "2", "3"])
    b.label((-1, 0), "-1", pos="below right", size="footnotesize", gap=2.6)
    for n, col in cols.items():
        a.function(lambda x, n=n: x**n - 1, -1.45, min(1.45, 3.5 ** (1 / n)), color=col, ymax=2.5)
        b.function(lambda x, n=n: x**n + 1, -1.45, min(1.45, 2.5 ** (1 / n)), color=col, ymax=3.5)
        y = -1.35 - 0.35 * (n - 2)
        a.segment((0.4, y), (0.65, y), color=col, width=1.2)
        a.label((0.65, y), f"n = {n}", pos="right", size="scriptsize", color=col)
    a.point((1, 0), color="ink", r=2.0)
    b.point((-1, 0), color="ink", r=2.0)
    a.caption = "$x^n - 1$"
    b.caption = "$x^n + 1$"
