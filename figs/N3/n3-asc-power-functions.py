"""N3, Chapter 10, fig:asc-power-functions.

The functions x^n on [0, 1] for n = 2, 5, 12, 30, 80. They all take the value 1 at x = 1. At x = 1 - delta with
delta = 0.1 their values are 0.81, 0.59, 0.28, 0.042 and 0.0002, so on the strip [1 - delta, 1] the later ones
fall by more than 1/2. Each delta fails in the same way for large n, since (1 - 1/n)^n <= 1/e.

The method: the program checks the five values at 0.9 and the bound (1 - 1/n)^n <= 1/e for n up to 1000.
"""

import math

from mhb.figlib import FULL, figure

NS = (2, 5, 12, 30, 80)
COLS = ("series1", "series2", "series3", "series4", "series5")
D = 0.1
assert [round(0.9 ** n, 4) for n in NS] == [0.81, 0.5905, 0.2824, 0.0424, 0.0002]
assert all((1 - 1 / n) ** n <= 1 / math.e for n in range(1, 1001))
XS = [i / 800 for i in range(801)]
ALT = ("Axes with x from 0 to 1 and y from 0 to 1. Five curves y = x^n start at 0 and end at the point (1, 1). The "
       "later curves stay near 0 for most of the interval and rise steeply near x = 1. A shaded strip covers x from "
       "0.9 to 1, and inside it the curves rise from different heights up to 1.")


@figure("n3-asc-power-functions", size=(FULL * 0.55, 2.3), aspect="auto", alt=ALT)
def powers(c):
    c.view(-0.12, 1.22, -0.14, 1.22)
    c.region([(1 - D, 0), (1, 0), (1, 1.05), (1 - D, 1.05)], color="muted", k=0.85)
    c.axes(0, 1.05, 0, 1.05, xlabel="x", ylabel="y", xticks=[0.5, 1 - D, 1], xticklabels=["0.5", "", "1"],
           yticks=[0.5, 1], over=0.15)
    c.label((1 - D, 0), r"1 - \delta", pos="below left", size="scriptsize", gap=2.6)
    for n, col in zip(NS, COLS):
        c.curve([(x, x ** n) for x in XS], color=col, width=0.8)
    c.label((0.6, 0.36), "x^2", pos="above left", size="scriptsize", color=COLS[0])
    c.point((1, 1))
