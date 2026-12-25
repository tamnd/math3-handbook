"""P4, Chapter 5, fig:ppp-opening. Clarke's squares of south London and the Poisson law.

Paired bars for the classes of 0, 1, 2, 3, 4 and 5 or more hits: the number of squares that Clarke observed, from
examples/P4/data/clarke1946.csv, and the number under the Poisson law of mean 537/576. The program checks the total
of 576 squares, the observed and the predicted numbers of the table, and that no class differs by more than 6.
"""

from _ppp import bar, column, pois
from mhb.figlib import FULL, figure

OBS = [int(x) for x in column("clarke1946.csv", "squares")]
LAM = 537 / 576
EXP = [576 * pois(k, LAM) for k in range(5)]
EXP.append(576 - sum(EXP))
assert OBS == [229, 211, 93, 35, 7, 1] and sum(OBS) == 576
assert all(abs(e - w) < 0.005 for e, w in zip(EXP, [226.74, 211.39, 98.54, 30.62, 7.14, 1.57]))
assert max(abs(o - e) for o, e in zip(OBS, EXP)) < 6

ALT = ("Paired bars for the squares with 0, 1, 2, 3, 4 and 5 or more hits. The observed numbers are 229, 211, 93, "
       "35, 7 and 1. The numbers under the Poisson law, 226.7, 211.4, 98.5, 30.6, 7.1 and 1.6, are close to them.")


@figure("p4-ppp-opening", size=(FULL, 2.2), aspect="auto", alt=ALT)
def opening(c):
    c.axes(-0.6, 5.6, 0, 262, xlabel="k", ylabel="", xticks=[0, 1, 2, 3, 4, 5], xticklabels=["0", "1", "2", "3", "4", r"\ge 5"], yticks=[0, 100, 200],
           over=0.1, origin=(-0.6, 0), zero="")
    for k, (o, e) in enumerate(zip(OBS, EXP)):
        bar(c, k - 0.36, k - 0.02, o, "series1", k=0.25)
        bar(c, k + 0.02, k + 0.36, e, "series2", k=0.65)
    for y, col, k, word in ((235, "series1", 0.25, "observed"), (205, "series2", 0.65, "Poisson")):
        c.region([(3.6, y - 8), (3.85, y - 8), (3.85, y + 8), (3.6, y + 8)], color=col, k=k, edge=col, width=0.4)
        c.text((3.95, y), word, size="footnotesize", pos="right")
