"""S22, Chapter 10, fig:tst-opening (index.md).

The tea test: 8 cups, 4 with the milk poured first. A taster who only guesses picks 4 of the 8 cups, and each of
the C(8, 4) = 70 choices is equally likely. The number of milk-first cups among the 4 picked is k with the chance
C(4, k) C(4, 4 - k) / 70: 1, 16, 36, 16, 1 out of 70. All four right has the chance 1/70, about 0.014.
"""
from fractions import Fraction
from math import comb

from mhb.figlib import FULL, figure
from s22_infer_draw import bars

WAYS = [comb(4, k) * comb(4, 4 - k) for k in range(5)]
assert WAYS == [1, 16, 36, 16, 1] and sum(WAYS) == comb(8, 4) == 70
CH = [Fraction(w, 70) for w in WAYS]
assert round(float(CH[4]), 3) == 0.014


@figure("s22-tst-opening", size=(FULL, 1.9), aspect="auto", alt="A bar chart of the number of milk-first cups found by a taster who guesses, from 0 to 4. The chances are 1, 16, 36, 16 and 1 out of 70, so the bars are low at 0 and 4 and highest at 2. The bar at 4, all four right, is in colour and labelled 1/70.")
def opening(c):
    c.axes(-0.6, 4.6, 0, 0.6, xticks=[0, 1, 2, 3, 4], yticks=[0, 0.2, 0.4], xlabel=r"\text{cups found}", ylabel=r"\text{chance}",
           origin=(-0.6, 0), zero="", over=0.05)
    bars(c, [(k, float(CH[k])) for k in range(4)], 0.6, color="muted", k=0.75)
    bars(c, [(4, float(CH[4]))], 0.6, color="accent", k=0.2)
    for k in range(5):
        c.label((k, float(CH[k])), rf"\tfrac{{{WAYS[k]}}}{{70}}", pos="above", size="footnotesize")
