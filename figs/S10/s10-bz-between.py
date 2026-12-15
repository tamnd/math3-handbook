"""S10, Chapter 1, fig:bz-between. The integers between -3 and 4: the six dots -2, -1, 0, 1, 2 and 3, with rings
at -3 and 4, which are not between."""

from mhb.figlib import FULL, figure
from _s10 import brace_under, signed_line

U = 0.42
A, B = -3, 4


@figure("s10-bz-between", size=(FULL, 1.5), alt="A number line from -5 to 6. Rings at -3 and 4, dots at -2, -1, 0, 1, 2 and 3, and a brace under the six dots.")
def between(c):
    X = signed_line(c, -5, 6, unit=U)
    inside = list(range(A + 1, B))
    assert len(inside) == 6
    for k in inside:
        c.point((X(k), 0), color="accent", r=2.4)
    for k in (A, B):
        c.point((X(k), 0), color="ink", r=2.4, hollow=True)
    brace_under(c, X, inside[0], inside[-1], 0, r"\text{6 integers}", depth=0.55)
