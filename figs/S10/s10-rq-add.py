"""S10, Chapter 9, fig:rq-add. The sum 2/3 + (-3/4) on a number line in twelfths: a move of +8/12 from 0, then a
move of -9/12, which ends at -1/12, one twelfth left of 0."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s10 import dot, move, signed_line

U = 3.6
A, B = Fraction(2, 3), Fraction(-3, 4)


@figure("s10-rq-add", size=(FULL, 1.9), alt="A number line from minus one half to 1 with a tick at every twelfth. A solid arrow above the line goes from 0 to two thirds and is labelled plus two thirds. A dashed arrow below the line goes from two thirds back to minus one twelfth and is labelled minus three quarters. A dot marks minus one twelfth.")
def add(c):
    labels = {Fraction(k, 12): "" for k in range(-6, 13)}
    labels.update({Fraction(-1, 2): r"-\tfrac{1}{2}", Fraction(0): "0", Fraction(1, 2): r"\tfrac{1}{2}",
                   Fraction(1): "1"})
    X = signed_line(c, Fraction(-1, 2), 1, unit=U, step=Fraction(1, 12), labels=labels)
    mid = move(c, X, 0, A, rise=0.5, label=r"+\tfrac{2}{3}")
    end = move(c, X, mid, B, rise=0.55, below=True, label=r"-\tfrac{3}{4}")
    assert end == A + B == Fraction(-1, 12)
    dot(c, X, end, label=r"-\tfrac{1}{12}", pos="above left")
    dot(c, X, mid, label=r"\tfrac{2}{3}", pos="above right")
