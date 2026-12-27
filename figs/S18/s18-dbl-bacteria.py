"""S18, Chapter 1, fig:dbl-bacteria (02-dbl-growth-factor.md).

Bars of height 100 * 2^n for n = 0..6 hours after noon. One unit of height stands for 800 bacteria, so that the
figure keeps the equal aspect.
"""
from mhb.figlib import FULL, figure

U = 800
counts = [100 * 2 ** n for n in range(7)]
assert counts[-1] == 6400 and counts[3] == 800
h = [q / U for q in counts]


@figure("s18-dbl-bacteria", size=(FULL * 0.8, 2.4), alt="Seven bars for the hours 0 to 6 after noon, with heights 100, 200, 400, 800, 1600, 3200 and 6400 bacteria. Three arrows marked times 2 join the tops of the last four bars, each to the next.")
def bacteria(c):
    c.axes(-0.6, 6.7, 0, 8.8, xlabel=r"\text{hours after noon}", ylabel=r"\text{bacteria}", xticks=list(range(7)),
           yticks=[2, 4, 6, 8], yticklabels=["1600", "3200", "4800", "6400"])
    for n in range(7):
        c.region([(n - 0.3, 0), (n + 0.3, 0), (n + 0.3, h[n]), (n - 0.3, h[n])], color="accent", k=0.6, edge="accent")
    for n in range(3, 6):
        c.arrow((n + 0.1, h[n] + 0.25), (n + 0.9, h[n + 1] + 0.1), color="muted", label=r"\times 2", pos="above left", at=0.5)
