"""T4, Chapter 11, fig:cnum-tunnell.

Tunnell's two counts for each of the 122 squarefree n <= 200. For odd n the left bar is A(n), the number of
integer points of x^2 + 2y^2 + 8z^2 = n, and the right bar is 2B(n), twice the number of integer points of
x^2 + 2y^2 + 32z^2 = n. For even n the bars are C(n/2) and 2D(n/2), from x^2 + 4y^2 + 8z^2 and x^2 + 4y^2 + 32z^2.
The bars are equal in 73 cases: the 64 numbers n = 5, 6, 7 mod 8, where both are 0, and nine more, marked by dots.

The method: the program counts the points by brute force, the second count as the points of the first form with
z even, and checks the totals in the caption.
"""

from math import isqrt

from mhb.figlib import FULL, figure


def count(m, beta, gamma):
    tot = ev = 0
    for z in range(-isqrt(m // gamma), isqrt(m // gamma) + 1):
        for y in range(-isqrt(m // beta), isqrt(m // beta) + 1):
            r = m - beta * y * y - gamma * z * z
            if r >= 0 and isqrt(r) ** 2 == r:
                k = 1 if r == 0 else 2
                tot += k
                ev += k if z % 2 == 0 else 0
    return tot, 2 * ev


def squarefree(n):
    return all(n % (k * k) for k in range(2, isqrt(n) + 1))


BARS = {n: count(n, 2, 8) if n % 2 else count(n // 2, 4, 8) for n in range(1, 201) if squarefree(n)}
EQUAL = [n for n, (u, v) in BARS.items() if u == v]
ZERO = [n for n in EQUAL if n % 8 in (5, 6, 7)]
DOTS = [n for n in EQUAL if n % 8 not in (5, 6, 7)]
assert len(BARS) == 122 and len(EQUAL) == 73 and len(ZERO) == 64
assert all(BARS[n] == (0, 0) for n in ZERO)
assert DOTS == [34, 41, 65, 137, 138, 145, 154, 161, 194]
TOP = max(max(v) for v in BARS.values())
assert TOP == 80

ALT = ("A bar chart over n from 1 to 200, with a pair of thin bars at each squarefree n: the first count on the left "
       "and twice the second count on the right, heights up to " + str(TOP) + ". At most n the two bars differ. "
       "Where n is 5, 6 or 7 mod 8 both bars are 0. Dots above n = 34, 41, 65, 137, 138, 145, 154, 161 and 194 mark "
       "the other numbers where the two bars are equal; the dots stand in a row above the bars.")

W = 0.42


@figure("t4-cnum-tunnell", size=(FULL, 2.4), aspect="auto", alt=ALT)
def bars(c):
    c.view(-9.0, 207.0, -12.0, TOP + 10.0)
    c.axes(0, 203.0, 0, TOP + 3.0, xlabel="n", ylabel="", xticks=(25, 50, 75, 100, 125, 150, 175, 200),
           yticks=(20, 40, 60, 80), zero="", over=0.4)
    for n, (u, v) in BARS.items():
        if u:
            c.polygon([(n - W, 0), (n, 0), (n, u), (n - W, u)], fill="series1", color="series1", width=0.2)
        if v:
            c.polygon([(n, 0), (n + W, 0), (n + W, v), (n, v)], fill="series2", color="series2", width=0.2)
    for n in DOTS:
        c.point((n, TOP + 6.0), r=1.5)
