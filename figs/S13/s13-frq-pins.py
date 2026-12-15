"""S13, Chapter 8, fig:frq-pins. Five groups throw a drawing pin 20 times each. The relative frequency of point up
for each group, and for all 100 throws together."""

from fractions import Fraction

from mhb.figlib import FILL, FULL, figure, tint
from _s13 import nf, plane

UP = [14, 11, 13, 9, 15]


@figure("s13-frq-pins", size=(FULL, 2.0), alt="A bar graph of the relative frequency of point up for five groups of 20 throws each: 0.7, 0.55, 0.65, 0.45 and 0.75. A sixth, darker bar for all 100 throws together is at 0.62, and a dashed line at 0.62 runs across the graph.")
def pins(c):
    rf = [Fraction(u, 20) for u in UP]
    whole = Fraction(sum(UP), 100)
    assert whole == Fraction(62, 100) and min(rf) <= whole <= max(rf)
    P = plane(c, 0, 7, 0, 1, ux=0.55, uy=1.5, ystep=Fraction(1, 4), yevery=1, names=("group", "relative frequency"),
              grid=False, numbers=False, at=(1.2, 0.0))
    for k in (0, Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), 1):
        if k:
            c.label(P((0, k)), nf(k), pos="left", size="scriptsize", gap=2)
    c.path([P((0, whole)), P((7, whole))], color="accent", width=0.8, dash="dashed", layer=FILL)
    for i, (r, name) in enumerate(zip(rf + [whole], "ABCDE" + "X"), start=1):
        k = 0.75 if i <= 5 else 0.45
        c.polygon([P((i - 0.3, 0)), P((i + 0.3, 0)), P((i + 0.3, r)), P((i - 0.3, r))], fill=tint("accent", k),
                  color="ink", width=0.6)
        c.label(P((i, r)), nf(r), pos="below", size="scriptsize", gap=2)
        c.label(P((i, 0)), r"\text{all}" if name == "X" else r"\text{" + name + "}", pos="below", size="scriptsize",
                gap=2)
