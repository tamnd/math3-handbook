"""S10, Chapter 6, fig:idv-how-many. (-18) / (-6): three moves of -6 take 0 to -18, so (-18) / (-6) = 3."""

from mhb.figlib import FULL, figure
from _s10 import dot, move, signed_line

U = 0.25
A, B = -18, -6


@figure("s10-idv-how-many", size=(FULL, 1.4), alt="A number line from -20 to 2. Three dashed arrows, each marked -6, go from 0 to -6, from -6 to -12 and from -12 to -18.")
def how_many(c):
    X = signed_line(c, -20, 2, unit=U, every=2)
    at, n = 0, 0
    while at > A:
        at = move(c, X, at, B, rise=0.45)
        n += 1
    assert at == A and n == A // B == 3
    dot(c, X, 0, hollow=True)
    dot(c, X, A)
