"""T4, Chapter 10, fig:cmul-class-numbers.

The class number h(D) for the 1000 discriminants -2000 <= D <= -3, plotted against |D|. The 13 discriminants with
h(D) = 1 are ringed, the last at |D| = 163. The largest value is h(-1991) = 56, and four discriminants have
h(D) >= 50: -1559, -1679, -1799 and -1991.

The method: h(D) is the number of primitive reduced forms [a, b, c] of discriminant D, listed with
|b| <= a <= c, b >= 0 when |b| = a or a = c, and gcd(a, b, c) = 1. The program counts them for each D.
"""

import math

from mhb.figlib import FULL, figure


def h(D):
    n, a = 0, 1
    while 3 * a * a <= -D:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a):
                continue
            c = (b * b - D) // (4 * a)
            if c < a or (a == c and b < 0):
                continue
            if math.gcd(math.gcd(a, abs(b)), c) == 1:
                n += 1
        a += 1
    return n


H = {D: h(D) for D in range(-2000, -2) if D % 4 in (0, 1)}
assert len(H) == 1000
ONE = sorted((D for D in H if H[D] == 1), reverse=True)
assert ONE == [-3, -4, -7, -8, -11, -12, -16, -19, -27, -28, -43, -67, -163]
assert max(H.values()) == 56 and [D for D in H if H[D] == 56] == [-1991]
assert sorted(D for D in H if H[D] >= 50) == [-1991, -1799, -1679, -1559]
assert H[-20] == 2 and H[-95] == 8

ALT = ("A scatter of 1000 small dots, the class number h(D) against |D| from 3 to 2000. The dots spread upward "
       "in a widening band, roughly like the square root of |D|, reaching 56 at |D| = 1991. Thirteen dots with "
       "h(D) = 1 at the far left, up to |D| = 163, are ringed.")


@figure("t4-cmul-class-numbers", size=(FULL, 2.6), aspect="auto", alt=ALT)
def class_numbers(c):
    c.view(-80, 2150, -4, 64)
    c.axes(0, 2100, 0, 58, xlabel="|D|", ylabel="h(D)", xticks=(0, 500, 1000, 1500, 2000),
           yticks=(10, 20, 30, 40, 50), zero="", over=3)
    for D, v in H.items():
        c.point((-D, v), color="series1", r=0.8)
    for D in ONE:
        c.point((-D, 1), color="series2", hollow=True, r=2.4)
    c.label((1991, 56), "-1991", pos="left", size="small")
