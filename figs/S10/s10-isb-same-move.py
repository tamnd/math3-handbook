"""S10, Chapter 4, fig:isb-same-move. (a) 3 - 5 is the move from 5 to 3, which is -2. (b) 3 + (-5) starts at 3
and moves 5 to the left, to -2. The two answers are the same."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s10 import dot, move, signed_line
from s10kit_isb import tag

U = 0.42
A, B = 3, 5


@figure("s10-isb-same-move", size=(FULL, 2.2), alt="Two number lines from -4 to 7. On the first a dashed arrow -2 goes from a hollow dot at 5 to a dot at 3. On the second a dashed arrow -5 goes from a dot at 3 to a dot at -2.")
def same_move(c):
    X = signed_line(c, -4, 7, unit=U, y=0)
    d = move(c, X, B, Fraction(A - B), y=0, rise=0.5)
    assert d == A
    dot(c, X, B, hollow=True)
    dot(c, X, A)
    tag(c, (X(-4) - 0.4, 0.15), "(a)")
    y = -1.2
    X = signed_line(c, -4, 7, unit=U, y=y)
    e = move(c, X, A, -B, y=y, rise=0.55)
    assert e == A - B == -2
    dot(c, X, A, y=y)
    dot(c, X, e, y=y)
    tag(c, (X(-4) - 0.4, y + 0.15), "(b)")
