"""S22, Chapter 10, fig:tst-many (06-tst-important.md).

k independent tests at the level 0.05, with every null hypothesis true. The chance that at least one of them
gives a significant result is 1 - 0.95^k: 0.05 for k = 1, 0.23 for k = 5 and 0.64 for k = 20.
"""
from mhb.figlib import FULL, figure
from s22_infer_draw import bars

K = list(range(1, 31))
CH = {k: 1 - 0.95 ** k for k in K}
assert [round(CH[k], 2) for k in (1, 5, 20)] == [0.05, 0.23, 0.64]


@figure("s22-tst-many", size=(FULL, 1.9), aspect="auto", alt="A bar chart of the chance of at least one significant result among k tests, for k from 1 to 30. The bars rise from 0.05 at k = 1 to 0.23 at k = 5, 0.64 at k = 20 and about 0.79 at k = 30. The bar at k = 20 is in colour.")
def many(c):
    c.axes(0, 31, 0, 1, xticks=[1, 5, 10, 15, 20, 25, 30], yticks=[0, 0.5, 1], xlabel=r"\text{tests } k",
           ylabel=r"\text{chance}", origin=(0, 0), zero="", over=0.04)
    bars(c, [(k, CH[k]) for k in K if k != 20], 0.7, color="muted", k=0.75, lw=0.3)
    bars(c, [(20, CH[20])], 0.7, color="accent", k=0.2, lw=0.3)
    c.label((20, CH[20]), "0.64", pos="above", size="footnotesize", math=False)
