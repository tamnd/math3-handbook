"""S10, Chapter 2, fig:opp-compare. Two negative numbers: -8 is 8 units from 0 and -3 is 3 units from 0. The one
with the larger absolute value lies further left, so -8 < -3."""

from mhb.figlib import FULL, figure
from _s10 import dot, signed_line
from s10kit_opp import from_zero

U = 0.5
A, B = -8, -3


@figure("s10-opp-compare", size=(FULL, 2.0), alt="A number line from -9 to 2 with dots at -8 and -3. A short brace under the line from -3 to 0 is marked 3, and a long brace from -8 to 0 is marked 8.")
def compare(c):
    assert abs(A) > abs(B) and A < B
    X = signed_line(c, -9, 2, unit=U)
    dot(c, X, A, label="-8")
    dot(c, X, B, label="-3")
    from_zero(c, X, B, label=r"\lvert -3 \rvert = 3", depth=0.42)
    from_zero(c, X, A, label=r"\lvert -8 \rvert = 8", depth=0.95)
