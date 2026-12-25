"""A7, Chapter 10, fig:dede-valuation. The 2-adic valuation on Q, with some numbers above their values.

The value of 2^n a/b with a and b odd is n. Filled points have value at least 0 and belong to the valuation ring Z_(2),
the ringed point 0 carries the units. The program computes every value from the fraction and checks that a number of
value at least 0 has an odd denominator.
"""

from fractions import Fraction as F

from mhb.figlib import WIDE, figure


def v2(q):
    n, a, b = 0, q.numerator, q.denominator
    while a % 2 == 0:
        a, n = a // 2, n + 1
    while b % 2 == 0:
        b, n = b // 2, n - 1
    return n


SHOWN = [F(3, 4), F(1, 4), F(5, 6), F(1, 2), F(-3), F(5, 7), F(1), F(2, 3), F(6), F(2), F(12, 5), F(4), F(8, 3), F(8)]
STACK = {n: [q for q in SHOWN if v2(q) == n] for n in range(-2, 4)}
assert sum(map(len, STACK.values())) == len(SHOWN) and all(STACK.values())
assert all((q.denominator % 2 == 1) == (v2(q) >= 0) for q in SHOWN)
assert all(v2(q * r) == v2(q) + v2(r) for q in SHOWN for r in SHOWN)
assert all(v2(q + r) >= min(v2(q), v2(r)) for q in SHOWN for r in SHOWN if q + r)

ALT = ("A horizontal line with the integers from -2 to 3. The points -2 and -1 are hollow, the points 0 to 3 are filled, "
       "and 0 has a ring. Above -2 stand 1/4 and 3/4, above -1 stand 1/2 and 5/6, above 0 stand 1, 5/7 and -3, above 1 "
       "stand 2, 6 and 2/3, above 2 stand 4 and 12/5, above 3 stand 8 and 8/3.")

COL = "accent"


def tex(q):
    sign, a, b = "-" if q < 0 else "", abs(q.numerator), q.denominator
    return f"{sign}{a}" if b == 1 else f"{sign}{a}/{b}"


@figure("a7-dede-valuation", size=(WIDE, 1.6), alt=ALT)
def valuation(c):
    c.arrow((-2.6, 0), (3.7, 0), color="muted", width=0.6)
    c.text((3.75, 0), "value", pos="right", size="footnotesize", color="muted")
    for n, qs in STACK.items():
        c.point((n, 0), str(n), pos="below", color=COL, hollow=n < 0, r=2.2, gap=7)
        for k, q in enumerate(reversed(qs)):
            c.label((n, 0.42 + 0.36 * k), tex(q), pos="center", size="small", color="ink" if n >= 0 else "muted")
    c.circle((0, 0), 0.13, color=COL, width=0.8)
    c.text((1.5, -0.62), "valuation ring", pos="center", size="footnotesize", color=COL)
    c.segment((-0.2, -0.45), (3.2, -0.45), color=COL, width=0.8)
