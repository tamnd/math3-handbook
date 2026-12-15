"""S6, Chapter 7, fig:rep-power-of-ten. Two fractions made into tenths, hundredths or thousandths: 7/20 = 35/100 (times
5 on top and bottom) and 3/8 = 375/1000 (times 125). Under each denominator are its prime factors: 20 = 2 x 2 x 5 and
8 = 2 x 2 x 2.

Method: for each denominator d, the program finds the smallest power of ten 10^k that d divides and the factor
10^k / d; the prime factors come from trial division and must be only 2 and 5.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, fr, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402


def factors(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out


def to_power(a, d):
    k = 0
    while (10 ** k) % d:
        k += 1
    m = 10 ** k // d
    return m, a * m, 10 ** k


CASES = [(7, 20), (3, 8)]
for a, d in CASES:
    assert set(factors(d)) <= {2, 5}


@figure("s6-rep-power-of-ten", size=(FULL, 1.5), alt="Two fractions made into decimals. 7 twentieths times 5 over 5 is 35 hundredths, 0.35. 3 eighths times 125 over 125 is 375 thousandths, 0.375. Under them, 20 is 2 times 2 times 5 and 8 is 2 times 2 times 2.")
def power_of_ten(c):
    kid(c)
    for i, (a, d) in enumerate(CASES):
        x = i * 6.2
        m, top, ten = to_power(a, d)
        assert F(top, ten) == F(a, d)
        c.label((x, 0.6), f"{fr(a, d)} = {fr(f'{a} \\times {m}', f'{d} \\times {m}')} = {fr(top, ten)} = {dec(F(a, d))}",
                pos="right", size="large")
        c.text((x, -0.35), f"{d} = " + " × ".join(str(p) for p in factors(d)), pos="right", size="normalsize",
               color="accent")
