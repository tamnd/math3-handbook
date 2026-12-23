"""T3, Chapter 10, fig:anls-opening. The absolute value of the sum of Lambda(n) e(n a) for n <= 100, with 32 fractions.

The program checks the number of the fractions with denominators up to 10, and the values at 1, 1/2, 1/3 and 1/6."""

from fractions import Fraction

import numpy as np

from _anls import farey, mangoldt, trig
from mhb.figlib import FULL, figure

A, F = mangoldt(100), farey(10)
V = dict(zip(F, np.abs(trig(A, F))))
assert len(F) == 32
for q, v in ((1, 94.045), (2, 85.734), (3, 40.451), (6, 36.289)):
    assert abs(V[Fraction(1, q)] - v) < 0.01
X = np.linspace(0, 1, 1601)
Y = np.abs(trig(A, X))
# A sharp minimum near 0 ends one piece of the curve and starts the next one. So no corner goes below the axis.
CUTS = [0, *(i for i in range(1, len(X) - 1) if Y[i] <= min(Y[i - 1], Y[i + 1])), len(X) - 1]
PEAKS = [f for f in F if V[f] > 19 and f != 1]
assert sorted({f.denominator for f in PEAKS}) == [2, 3, 5, 6, 10]
print({str(f): round(float(V[f]), 2) for f in F})
ALT = ("A curve over the numbers from 0 to 1, symmetric about one half, with 32 dots on it. It has high thin peaks: 94 at 0 and "
       "at 1, 86 at one half, 40 at one third and two thirds, 36 at one sixth and five sixths. There are lower peaks near 20 "
       "at fractions with the denominators 5 and 10. Between the peaks the curve is mostly below 15.")


@figure("t3-anls-opening", size=(FULL * 0.98, 2.6), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 1, 0, 100, xlabel=r"\alpha", ylabel=r"|S(\alpha)|", xticks=[0.25, 0.5, 0.75, 1],
           xticklabels=["0.25", "0.5", "0.75", "1"], yticks=[50, 100], over=0.04, zero="0")
    for i, j in zip(CUTS, CUTS[1:]):
        c.curve(list(zip(X[i:j + 1], Y[i:j + 1])), width=0.7)
    for f in F:
        c.point((float(f), V[f]), r=1.3)
    for f in PEAKS:
        c.label((float(f), V[f]), rf"\frac{{{f.numerator}}}{{{f.denominator}}}", pos="above", size="small")
