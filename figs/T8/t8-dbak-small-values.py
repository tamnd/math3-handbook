"""T8, Chapter 6, fig:dbak-small-values. |a log 2 - b log 3| for the best a against b = 1, ..., 1000, on logarithmic axes.

The program checks that the points with b >= 3 are above b^-2, that b = 2 is below it, and that all are above 3^-b / 2.
"""

from math import log, log10

from mhb.figlib import figure

R = log(3) / log(2)
VAL = {b: abs(b * R - round(b * R)) * log(2) for b in range(1, 1001)}
assert all((v > b**-2) == (b >= 3) for b, v in VAL.items())
assert all(v > 0.5 * 3.0**-b for b, v in VAL.items())
MARK = [b for b in VAL if VAL[b] == min(VAL[k] for k in range(1, b + 1))]
assert MARK == [1, 2, 5, 12, 41, 53, 306, 665]

ALT = ("Axes with b from 1 to 1000 and the value of the form from 1 down to one millionth, both logarithmic. From b "
       "= 3 on, a cloud of points lies between 1 and the straight line b^-2. Eight larger points mark the best "
       "pairs, each lower than every point to its left. The curve 3^-b/2 falls steeply and leaves the picture near b "
       "= 12.")


@figure("t8-dbak-small-values", size=(4.9, 3.0), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.45, 3.3, -6.6, 0.7)
    c.axes(0, 3, -6, 0, xlabel="", ylabel="", xticks=[0, 1, 2, 3], yticks=[0, -2, -4, -6],
           xticklabels=["1", "10", "10^2", "10^3"], yticklabels=["1", "10^{-2}", "10^{-4}", "10^{-6}"], over=0)
    for b, v in VAL.items():
        if b not in MARK:
            c.point((log10(b), log10(v)), color="muted", r=0.6)
    for b in MARK:
        c.point((log10(b), log10(VAL[b])), color="accent", r=1.7)
    c.path([(0, 0), (3, -6)], color="ink", width=0.9)
    xs = [1 + k * 0.05 for k in range(0, 250)]
    c.path([(log10(x), log10(0.5) - x * log10(3)) for x in xs if log10(0.5) - x * log10(3) >= -6], color="ink", width=0.9,
           dash="dashed")
    c.label((2.05, -4.3), "b^{-2}", pos="below left", color="ink")
    c.label((0.93, -4.6), r"\frac12 3^{-b}", pos="left", color="ink")
    c.label((3.08, 0), "b", pos="right")
    c.label((log10(665), log10(VAL[665])), "(1054, 665)", pos="below", size="footnotesize", color="accent")
