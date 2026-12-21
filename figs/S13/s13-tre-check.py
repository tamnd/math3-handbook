"""S13, Chapter 9, fig:tre-check. The class tossed three coins 400 times. The bars are the relative frequencies of
0, 1, 2 and 3 heads; the dashed marks are the probabilities 1/8, 3/8, 3/8 and 1/8 from the tree."""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint
from _s13 import nf, plane

CLASS = [52, 148, 152, 48]
PROB = [Fraction(1, 8), Fraction(3, 8), Fraction(3, 8), Fraction(1, 8)]


@figure("s13-tre-check", size=(FULL, 1.9), alt="A bar graph for 400 tosses of three coins by the class. The relative frequencies of 0, 1, 2 and 3 heads are 0.13, 0.37, 0.38 and 0.12. A dashed mark across each bar shows the probability: 0.125, 0.375, 0.375 and 0.125. Each bar is close to its mark.")
def check(c):
    assert sum(CLASS) == 400 and sum(PROB) == 1
    P = plane(c, 0, 4.5, 0, Fraction(1, 2), ux=0.85, uy=3.0, ystep=Fraction(1, 8), names=("heads", "relative frequency"),
              grid=False, numbers=False, at=(1.0, 0.0))
    for k in (Fraction(1, 8), Fraction(1, 4), Fraction(3, 8), Fraction(1, 2)):
        c.label(P((0, k)), nf(k), pos="left", size="scriptsize", gap=2)
    for h, (n, p) in enumerate(zip(CLASS, PROB)):
        x = h + 0.8
        r = Fraction(n, 400)
        assert abs(r - p) < Fraction(1, 50)
        c.polygon([P((x - 0.25, 0)), P((x + 0.25, 0)), P((x + 0.25, r)), P((x - 0.25, r))], fill=tint("accent", 0.75),
                  color="ink", width=0.6)
        c.path([P((x - 0.38, p)), P((x + 0.38, p))], color="ink", width=1.0, dash="dashed")
        c.label(P((x, 0)), str(h), pos="below", size="scriptsize", gap=2)
        c.label(P((x, max(r, p))), nf(r), pos="above", size="scriptsize", gap=3)
