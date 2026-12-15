"""F1, Chapter 11, fig:decimal-expansion. The long division of 1 by 7 as a cycle of remainders.

Each node is a remainder r. The arrow from r carries the digit 10r div 7 and leads to the next remainder 10r mod 7.
The remainders 1, 3, 2, 6, 4, 5 come back to 1, so the digits 1, 4, 2, 8, 5, 7 repeat. The method: the program runs
the long division, stops at the first remainder that comes again, and checks the cycle and the digits against
1/7 = 0.142857142857...
"""

import math

from mhb.figlib import figure, style


def divide(p, q):
    """The digits and the remainders of p/q after the point, until a remainder repeats."""
    r, seen, digits, rems = p % q, [], [], []
    while r not in seen:
        seen.append(r)
        rems.append(r)
        digits.append(10 * r // q)
        r = 10 * r % q
    return digits, rems, r


DIGITS, REMS, BACK = divide(1, 7)
assert DIGITS == [1, 4, 2, 8, 5, 7] and REMS == [1, 3, 2, 6, 4, 5] and BACK == 1
assert str(10 ** 12 // 7) == "142857142857"

ALT = ("Six circles on a ring, marked 1, 3, 2, 6, 4, 5 in the clockwise order, starting at the top. Arrows go "
       "clockwise from each circle to the next, and from 5 back to 1. The arrows carry the digits 1, 4, 2, 8, 5, 7. "
       "In the middle: 1/7 = 0.142857 with a bar over the six digits.")

R = 0.95


def place(k):
    t = math.pi / 2 - 2 * math.pi * k / len(REMS)
    return (R * math.cos(t), R * math.sin(t))


@figure("f1-decimal-expansion", size=(2.4, 2.4), alt=ALT)
def cycle(c):
    n = len(REMS)
    for k, r in enumerate(REMS):
        p = place(k)
        c.circle(p, 0.17, color="accent" if k == 0 else "ink", width=style.CTRL)
        c.label(p, str(r), pos="center", color="accent" if k == 0 else "ink")
    for k in range(n):
        t0 = math.pi / 2 - 2 * math.pi * k / n - 0.22
        t1 = math.pi / 2 - 2 * math.pi * (k + 1) / n + 0.22
        ts = [t0 + (t1 - t0) * i / 20 for i in range(21)]
        c.path([(R * math.cos(t), R * math.sin(t)) for t in ts], color="muted", width=style.CTRL, arrow="->")
        tm = (t0 + t1) / 2
        c.label(((R + 0.24) * math.cos(tm), (R + 0.24) * math.sin(tm)), str(DIGITS[k]), pos="center",
                color="accent", size="footnotesize")
    c.label((0, 0), r"\tfrac17 = 0.\overline{142857}", pos="center", size="footnotesize")
