"""T4, Chapter 4, fig:mord-rationals.

The 127 rationals x = p/q in [-10, 10] with H(x) = max(|p|, q) <= 10, each a tick on a number line. A tick is the
taller the smaller H(x) is: it rises from the line to the height (11 - H(x))/10, from 1 for the integers 0 and +-1
down to 0.1 at height 10.

The method: the program lists the reduced fractions p/q with q >= 1 and max(|p|, q) <= 10, and checks that there
are 127 of them, all in [-10, 10], with 3 of height at most 1, 7 of height at most 2 and 15 of height at most 3. It
also checks that only integers lie beyond 5 in absolute value.
"""

from fractions import Fraction as Fr
from math import gcd

from mhb.figlib import FULL, figure


def height(x):
    return max(abs(x.numerator), x.denominator)


RATS = sorted({Fr(p, q) for q in range(1, 11) for p in range(-10, 11) if gcd(p, q) == 1 and max(abs(p), q) <= 10})
assert len(RATS) == 127 and all(-10 <= x <= 10 for x in RATS)
assert all(x.denominator == 1 for x in RATS if abs(x) > 5)
assert [sum(height(x) <= m for x in RATS) for m in (1, 2, 3)] == [3, 7, 15]

ALT = ("A horizontal number line from -10 to 10 with a vertical tick at each of 127 rational numbers. The ticks "
       "rise from the line, dense and tall between -1 and 1, where most fractions with small denominators lie, and "
       "become sparse and short toward -10 and 10. Beyond 5 and -5 only the integers appear.")


@figure("t4-mord-rationals", size=(FULL, 1.3), aspect="auto", alt=ALT)
def rationals(c):
    c.view(-10.6, 10.6, -0.4, 1.05)
    c.number_line(-10, 10, step=5, labels=True, arrows="")
    for x in RATS:
        c.segment((float(x), 0), (float(x), (11 - height(x)) / 10), color="accent", width=0.5)
