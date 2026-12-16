"""G1, Chapter 4, fig:tcon-comb. The comb space and the deleted comb space.

(a) The comb space K: the base [0, 1] x {0}, the tooth T_0 = {0} x [0, 1] and the teeth T_n = {1/n} x [0, 1] for
n = 1, ..., N. A path (accent) runs from the point (1/3, 0.7) down the tooth T_3 and along the base to (0, 0); the
program builds it as one polyline and checks that each of its vertices lies on K. (b) The deleted comb space D: the
same with T_0 removed except for its ends (0, 0), on the base, and (0, 1), drawn as a dot.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

N = 30
SX = 1.9                                   # the drawn length of the unit on the x-axis


def on_comb(x, y):
    return (y == 0 and 0 <= x <= 1) or (0 <= y <= 1 and (x == 0 or (x > 0 and (1 / x).denominator == 1)))


PATH = [(Fraction(1, 3), Fraction(7, 10)), (Fraction(1, 3), Fraction(0)), (Fraction(0), Fraction(0))]
assert all(on_comb(x, y) for x, y in PATH)
assert not on_comb(Fraction(2, 5), Fraction(1, 2))
ALT = ("Two panels of combs. (a) A horizontal base with vertical teeth at x = 1, 1/2, 1/3 and so on, crowding to the "
       "left, and a full tooth at x = 0; a coloured path runs down the tooth at 1/3 and left along the base to the "
       "corner. (b) The same comb without the tooth at x = 0, and a single dot at its top, (0, 1).")


@figure("g1-tcon-comb", size=(FULL, 1.9), panels=2, alt=ALT)
def comb(a, b):
    for c in (a, b):
        c.view(-0.3, SX + 0.15, -0.25, 1.15)
        c.segment((0, 0), (SX, 0), color="ink", width=0.9)
        for n in range(1, N + 1):
            c.segment((SX / n, 0), (SX / n, 1), color="ink", width=0.8 if n < 10 else 0.45)
        c.label((SX, 0), "1", pos="below", size="footnotesize", gap=3)
    a.segment((0, 0), (0, 1), color="ink", width=0.9)
    a.label((0, 0.5), "T_0", pos="left", size="footnotesize", gap=3)
    a.path([(SX * float(x), float(y)) for x, y in PATH], color="accent", width=2.0)
    a.point((SX / 3, 0.7), r=1.8, color="accent")
    b.point((0, 1), r=1.8, color="accent")
    b.label((0, 1), "(0, 1)", pos="left", size="footnotesize", gap=3)
