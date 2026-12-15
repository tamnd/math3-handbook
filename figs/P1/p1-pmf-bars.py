"""P1, Chapter 3, fig:rv-pmf-bars. Two probability mass functions as bars.

(a) The number of heads in four tosses of a fair coin: p(k) = C(4, k)/16 for k = 0, ..., 4. (b) The toss of the first
head with a fair coin: p(n) = 2^{-n} for n = 1, 2, 3, ..., with infinitely many bars whose heights add up to 1. The
program checks both sums, the second one by the partial sums 1 - 2^{-N}.
"""

from fractions import Fraction
from math import comb

from mhb.figlib import FULL, figure, style, tint

BIN = [Fraction(comb(4, k), 16) for k in range(5)]
GEO = [Fraction(1, 2 ** n) for n in range(1, 9)]
assert sum(BIN) == 1 and sum(GEO) == 1 - Fraction(1, 2 ** 8)

ALT = ("Two bar charts. On the left bars over 0 to 4 with heights 1/16, 4/16, 6/16, 4/16, 1/16. On the right bars "
       "over 1 to 8 with heights 1/2, 1/4, 1/8 and so on, each half the one before, followed by dots.")

H = 4.0


def bars(c, xs, ps, labels):
    for x, p in zip(xs, ps):
        h = float(p) * H
        c.polygon([(x - 0.3, 0), (x + 0.3, 0), (x + 0.3, h), (x - 0.3, h)], fill=tint("accent", 0.55), color="ink",
                  width=style.GRID)
        c.label((x, 0), str(x), pos="below", size="footnotesize")
    for x, p, lab in labels:
        c.label((x, float(p) * H), lab, pos="above", size="footnotesize")


@figure("p1-pmf-bars", size=(FULL, 1.9), panels=2, share=True, ratios=(5.6, 9.6), aspect="auto", alt=ALT)
def pmf(a, b):
    bars(a, range(5), BIN, [(0, BIN[0], r"\tfrac1{16}"), (2, BIN[2], r"\tfrac6{16}"), (4, BIN[4], r"\tfrac1{16}")])
    a.segment((-0.6, 0), (4.6, 0), color="ink", width=style.AXIS)
    a.caption = "heads in four tosses"
    bars(b, range(1, 9), GEO, [(1, GEO[0], r"\tfrac12"), (2, GEO[1], r"\tfrac14"), (3, GEO[2], r"\tfrac18")])
    b.segment((0.4, 0), (9.2, 0), color="ink", width=style.AXIS)
    b.label((9.0, 0.25), r"\cdots", pos="center", size="footnotesize")
    b.caption = "toss of the first head"
