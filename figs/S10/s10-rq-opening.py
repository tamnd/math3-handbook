"""S10, Chapter 9, fig:rq-opening. The level of a lake, 3/4 of a metre below the mark, as the number -3/4 = -0.75
on a number line in quarters, with its opposite 3/4 at the same distance on the other side of 0."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s10 import brace_under, dot, mirror, signed_line

U = 1.5
Q = Fraction(3, 4)


@figure("s10-rq-opening", size=(FULL, 1.7), alt="A number line from -2 to 2 with a tick at every quarter. A dot at minus three quarters, labelled minus three quarters equals -0.75, and a dot at three quarters, joined by a dashed arch over 0. A brace under the line from minus three quarters to 0 reads 3 quarters.")
def opening(c):
    assert -Q == Fraction(-75, 100)
    X = signed_line(c, -2, 2, unit=U, step=Fraction(1, 4), every=4)
    mirror(c, X, Q, rise=0.5)
    dot(c, X, -Q, label=r"-\tfrac{3}{4} = -0.75", pos="above left")
    dot(c, X, Q, label=r"\tfrac{3}{4}", pos="above right")
    brace_under(c, X, -Q, 0, y=0, text=r"3 \text{ quarters}", size="footnotesize", depth=0.42)
