"""S10, Chapter 1, fig:bz-halves. Numbers between the integers: -5, -1.5, -1/2, 0 and 2 on one number line, in
order from the left."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s10 import dot, signed_line

U = 0.55
PTS = [(-5, "-5"), (Fraction(-3, 2), "-1.5"), (Fraction(-1, 2), r"-\tfrac{1}{2}"), (0, "0"), (2, "2")]


@figure("s10-bz-halves", size=(FULL, 1.2), alt="A number line from -6 to 3 with dots at -5, -1.5, minus one half, 0 and 2.")
def halves(c):
    vals = [v for v, _ in PTS]
    assert vals == sorted(vals)
    X = signed_line(c, -6, 3, unit=U)
    for v, lab in PTS:
        dot(c, X, v, label=lab)
