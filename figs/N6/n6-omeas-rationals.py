"""N6, Chapter 3, fig:omeas-rationals. Short intervals around the rationals of [0, 1].

The rationals of [0, 1] are listed by denominator: r_1 = 0, r_2 = 1, r_3 = 1/2, r_4 = 1/3, r_5 = 2/3, r_6 = 1/4,
r_7 = 3/4, r_8 = 1/5, ... (as in alg:riem-rationals of Chapter 1). The n-th row from the top draws the open interval of
length eps * 2^(-n) centred at r_n, for n = 1, ..., 8, drawn for eps = 1 so that the short ones stay visible. The
lengths of all the intervals add up to eps, so the outer measure of the rationals of [0, 1] is at most eps for
every eps > 0, and so it is 0.

The program lists the rationals, checks that there are no repeats, and checks the total length of the 8 drawn
intervals, 1 - 1/2^8.
"""

from fractions import Fraction
from math import gcd

from mhb.figlib import FULL, figure

RS = [Fraction(0), Fraction(1)]
q = 2
while len(RS) < 8:
    RS += [Fraction(p, q) for p in range(1, q) if gcd(p, q) == 1]
    q += 1
RS = RS[:8]
assert len(set(RS)) == 8 and RS[2] == Fraction(1, 2) and RS[7] == Fraction(1, 5)
EPS = Fraction(1)
LENS = [EPS / 2 ** n for n in range(1, 9)]
assert sum(LENS) == EPS - Fraction(1, 2 ** 8)
H = 0.2

ALT = ("Eight rows above a number line from 0 to 1. Row n has a dot at the n-th rational, in the order 0, 1, 1/2, "
       "1/3, 2/3, 1/4, 3/4, 1/5, and a bar centred at it whose length halves from row to row, starting at 1/2.")


@figure("n6-omeas-rationals", size=(FULL * 0.9, 2.1), aspect="auto", alt=ALT)
def rationals(p):
    p.number_line(-0.25, 1.25, step=0.25, y=0, labels=False, over=0.1)
    for x in (0, 0.5, 1):
        p.label((x, 0), f"{x:g}", pos="below", size="footnotesize", gap=3)
    for n, (r, L) in enumerate(zip(RS, LENS), start=1):
        y = H * (9 - n)
        a, b = float(r - L / 2), float(r + L / 2)
        p.segment((a, y), (b, y), color="accent", width=2.2)
        p.point((float(r), y), color="ink", r=1.1)
        lab = r"\varepsilon/2" if n == 1 else rf"\varepsilon/2^{{{n}}}"
        p.label((1.35, y), lab, pos="right", size="footnotesize", gap=1)
        frac = str(r) if r.denominator > 1 else str(r.numerator)
        p.label((-0.35, y), rf"r_{{{n}}} = {frac}", pos="left", size="footnotesize", gap=1)
    p.view(-0.75, 1.6, -0.25, H * 8.5)
