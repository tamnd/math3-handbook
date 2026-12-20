"""T4, Chapter 7, fig:eccr-ecm-orders.

How the group orders spread for p = 599. For each of the 1000 curves y^2 = x^3 + ax + b over F_599 with
1 <= a <= 40 and 1 <= b <= 25, the order #E(F_599) is counted, and the figure draws one bar for each order between
552 and 648, of height the number of curves with that order. The bars of the 13-smooth orders are dark.

The method: the program counts points by the number of square roots of x^3 + ax + b for each x, and checks that no
curve is singular, that every order lies in the Hasse interval, that the orders run from 552 to 648 with 97 distinct
values, that 288 curves have a 13-smooth order and that 9 curves have order 640.
"""

from collections import Counter
from math import isqrt

from mhb.figlib import FULL, figure

P = 599
SQ = [0] * P
for y in range(P):
    SQ[y * y % P] += 1


def largest_prime(n):
    big, d = 1, 2
    while d * d <= n:
        while n % d == 0:
            big, n = d, n // d
        d += 1
    return max(big, n) if n > 1 else big


C = Counter()
for a in range(1, 41):
    for b in range(1, 26):
        assert (4 * a ** 3 + 27 * b * b) % P
        C[1 + sum(SQ[(x ** 3 + a * x + b) % P] for x in range(P))] += 1
assert sum(C.values()) == 1000
assert all((n - P - 1) ** 2 <= 4 * P for n in C)
assert min(C) == 552 and max(C) == 648 and len(C) == 97
SMOOTH = {n for n in C if largest_prime(n) <= 13}
assert sum(C[n] for n in SMOOTH) == 288 and C[640] == 9 and max(C.values()) == 39
assert isqrt(4 * P) == 48

ALT = ("A bar chart. The horizontal axis runs over the orders 552 to 648 of curves over F_599, with ticks every 20. "
       "Each bar counts how many of the 1000 curves have that order; the tallest bar, at 576, counts 39. The bars "
       "of the 13-smooth orders, among them 560, 576, 588, 600, 624 and 640, are dark: 288 curves in all.")

X0 = 550


def X(n):
    return (n - X0) * 0.1


def Y(k):
    return k * 0.1


@figure("t4-eccr-ecm-orders", size=(FULL, 2.4), aspect=None, alt=ALT)
def orders(c):
    c.view(-1.0, 10.4, -1.0, 4.3)
    c.segment((0, 0), (X(651), 0), color="muted", width=0.6)
    c.segment((0, 0), (0, Y(41)), color="muted", width=0.6)
    for n in range(560, 650, 20):
        c.tick((X(n), 0), (0, 1))
        c.label((X(n), 0), str(n), pos="below", size="footnotesize")
    for k in range(0, 41, 10):
        c.tick((0, Y(k)), (1, 0))
        c.label((0, Y(k)), str(k), pos="left", size="footnotesize")
    for n, k in sorted(C.items()):
        box = [(X(n) - 0.04, 0), (X(n) + 0.04, 0), (X(n) + 0.04, Y(k)), (X(n) - 0.04, Y(k))]
        c.region(box, color="ink" if n in SMOOTH else "muted", k=0.1 if n in SMOOTH else 0.7)
    top = max(C[n] for n in range(637, 644))
    c.label((X(640), Y(top) + 0.1), "640", pos="above", size="footnotesize")
    c.label((X(576), Y(C[576])), "576", pos="above", size="footnotesize")
    c.text((X(600), -0.8), r"order $\#E(\mathbb{F}_{599})$", pos="center", size="footnotesize")
