"""T8, Chapter 6, fig:dbak-places. The terms of h(2/3) and h(3/2) at the places infinity, 2, 3, 5 of the rational numbers.

The program computes log max(1, |x|_v) for each place and checks that both sums are log 3.
"""

from fractions import Fraction
from math import log

from mhb.figlib import figure

PLACES = ["oo", 2, 3, 5]


def term(x, v):
    if v == "oo":
        return max(0.0, log(abs(x)))
    k, y = 0, Fraction(x)
    while y.numerator % v == 0:
        y, k = y / v, k + 1
    while y.denominator % v == 0:
        y, k = y * v, k - 1
    return max(0.0, -k * log(v))


ROWS = {x: [term(x, v) for v in PLACES] for x in (Fraction(2, 3), Fraction(3, 2))}
for t in ROWS.values():
    assert abs(sum(t) - log(3)) < 1e-12
assert [k for k, t in enumerate(ROWS[Fraction(2, 3)]) if t] == [2]
assert [k for k, t in enumerate(ROWS[Fraction(3, 2)]) if t] == [0, 1]

ALT = ("Two bar charts with the places infinity, 2, 3 and 5. For 2/3 there is one bar, of height log 3, at the place 3. For 3/2 "
       "there is a bar of height log(3/2) at infinity and a bar of height log 2 at the place 2.")


@figure("t8-dbak-places", size=(4.7, 2.1), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.3, 10.2, -0.55, 1.55)
    names = {(0, 2): r"\log3", (1, 0): r"\log\frac32", (1, 1): r"\log2"}
    for i, (x, t) in enumerate(ROWS.items()):
        x0 = 5.4 * i
        c.segment((x0, 0), (x0 + 4.4, 0), color="ink", width=0.7)
        c.label((x0 + 2.2, 1.32), rf"h(\tfrac{{{x.numerator}}}{{{x.denominator}}})", pos="above")
        for k, v in enumerate(PLACES):
            u = x0 + 0.4 + 1.05 * k
            if t[k]:
                c.region([(u, 0), (u + 0.5, 0), (u + 0.5, t[k]), (u, t[k])], color=f"series{i + 1}", k=0.5,
                         edge=f"series{i + 1}")
                c.label((u + 0.25, t[k]), names[i, k], pos="above", size="footnotesize")
            c.label((u + 0.25, 0), r"\infty" if v == "oo" else str(v), pos="below")
