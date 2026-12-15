"""S10, Chapter 4, fig:isb-distance. The distance between two numbers: (a) between -3 and 5 it is 8, (b) between
-7 and -2 it is 5."""

from mhb.figlib import FULL, figure
from _s10 import brace_under, dot, signed_line
from s10kit_isb import tag

U = 0.36
ROWS = [(-3, 5), (-7, -2)]


@figure("s10-isb-distance", size=(FULL, 2.4), alt="Two number lines from -8 to 6. On the first, dots at -3 and 5 with a brace under the line between them marked 8. On the second, dots at -7 and -2 with a brace marked 5.")
def distance(c):
    for i, (a, b) in enumerate(ROWS):
        y = -i * 1.3
        X = signed_line(c, -8, 6, unit=U, y=y)
        dot(c, X, a, y=y)
        dot(c, X, b, y=y)
        d = abs(b - a)
        assert d == abs(a - b)
        brace_under(c, X, a, b, y=y, text=str(d), size="footnotesize", depth=0.42)
        tag(c, (X(-8) - 0.4, y + 0.1), f"({'ab'[i]})")
    assert [abs(b - a) for a, b in ROWS] == [8, 5]
