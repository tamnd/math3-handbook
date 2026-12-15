"""S10, Chapter 2, fig:opp-two-answers. The numbers with absolute value 3: the two points 3 and -3, each 3 units
from 0."""

from mhb.figlib import FULL, figure
from _s10 import dot, signed_line
from s10kit_opp import from_zero

U = 0.5
D = 3


@figure("s10-opp-two-answers", size=(FULL, 1.5), alt="A number line from -5 to 5 with dots at -3 and 3 and braces from 0 to each of them, each marked 3.")
def two(c):
    X = signed_line(c, -5, 5, unit=U)
    for v in (-D, D):
        assert abs(v) == D
        dot(c, X, v, label=str(v))
        from_zero(c, X, v, label="3", depth=0.45)
