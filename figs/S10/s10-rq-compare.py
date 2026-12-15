"""S10, Chapter 9, fig:rq-compare. The numbers -3/4 = -9/12 and -2/3 = -8/12 on a number line from -1 to 0 in
twelfths: -3/4 is further left, so -3/4 < -2/3."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s10 import dot, signed_line

U = 4.6
A, B = Fraction(-3, 4), Fraction(-2, 3)


@figure("s10-rq-compare", size=(FULL, 1.25), alt="A number line from -1 to 0 with a tick at every twelfth. A dot at minus three quarters, which is minus nine twelfths, and a dot at minus two thirds, which is minus eight twelfths, one tick to its right.")
def compare(c):
    assert A < B and A == Fraction(-9, 12) and B == Fraction(-8, 12)
    labels = {Fraction(k, 12): "" for k in range(-12, 1)}
    labels[Fraction(-1)] = "-1"
    labels[Fraction(0)] = "0"
    labels[Fraction(-1, 2)] = r"-\tfrac{1}{2}"
    X = signed_line(c, -1, 0, unit=U, step=Fraction(1, 12), labels=labels)
    dot(c, X, A, label=r"-\tfrac{3}{4} = -\tfrac{9}{12}", pos="above left")
    dot(c, X, B, label=r"-\tfrac{2}{3} = -\tfrac{8}{12}", pos="above right")
