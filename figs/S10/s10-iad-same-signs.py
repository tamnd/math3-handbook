"""S10, Chapter 3, fig:iad-same-signs. Two numbers with the same sign: (a) 3 + 5 = 8 with two moves to the right;
(b) -3 + (-5) = -8 with two moves to the left. The size of the sum is 3 + 5 = 8 in both."""

from mhb.figlib import FULL, figure
from _s10 import dot, move, signed_line
from s10kit_iad import tag

U = 0.3


@figure("s10-iad-same-signs", size=(FULL, 1.9), alt="Two number lines from -9 to 9. On the first, a move of +3 from 0 and then +5 ends at 8. On the second, a move of -3 from 0 and then -5 ends at -8.")
def same(c):
    for i, (a, b) in enumerate([(3, 5), (-3, -5)]):
        y = -i * 1.1
        X = signed_line(c, -9, 9, unit=U, y=y)
        m = move(c, X, 0, a, y=y, rise=0.35)
        e = move(c, X, m, b, y=y, rise=0.5)
        assert e == a + b
        dot(c, X, 0, y=y, r=2.0, color="ink")
        dot(c, X, e, y=y, r=2.2, hollow=True)
        sb = f"({b})" if b < 0 else f"{b}"
        tag(c, (X(-9) - 0.45, y + 0.2), f"({'ab'[i]})", size="footnotesize")
