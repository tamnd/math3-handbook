"""T4, Chapter 6, fig:ecff-counts.

The ratio a_p / (2 sqrt(p)) for the curve y^2 + y = x^3 - x, with one dot for each of the 1228 primes p < 10^4 other
than 37, plotted against p. The dashed lines at -1 and 1 are Hasse's bound, and every dot lies between them.

The method: the program counts the points over F_p by the Legendre symbol of 4x^3 - 4x + 1 (by a table of squares;
by search for p = 2), forms a_p = p + 1 - #E(F_p), checks the values a_2, ..., a_23 = -2, -3, -2, -1, -5, -2, 0, 0, 2
of the text, the number 1228 of primes, |a_p| <= 2 sqrt(p), and the largest and smallest ratios, 0.99648 at
p = 2671 and -0.99451 at p = 8839.
"""

from math import sqrt

from mhb.figlib import FULL, figure


def primes(n):
    s = bytearray([1]) * n
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n) if s[i]]


def count(p):
    if p == 2:
        return 1 + sum(1 for x in range(2) for y in range(2) if (y * y + y - x ** 3 + x) % 2 == 0)
    sq = [0] * p
    for y in range(p):
        sq[y * y % p] += 1
    return 1 + sum(sq[(4 * x ** 3 - 4 * x + 1) % p] for x in range(p))


ROWS = []
for p in primes(10000):
    if p != 37:
        a = p + 1 - count(p)
        assert a * a <= 4 * p
        ROWS.append((p, a / (2 * sqrt(p))))
assert len(ROWS) == 1228
A = {p: p + 1 - count(p) for p in (2, 3, 5, 7, 11, 13, 17, 19, 23)}
assert list(A.values()) == [-2, -3, -2, -1, -5, -2, 0, 0, 2]
HI = max(ROWS, key=lambda r: r[1])
LO = min(ROWS, key=lambda r: r[1])
assert HI[0] == 2671 and round(HI[1], 5) == 0.99648 and LO[0] == 8839 and round(LO[1], 5) == -0.99451

ALT = ("A plot of 1228 small dots, one for each prime p below 10000, with p on the horizontal axis and the ratio "
       "a_p / (2 sqrt p) on the vertical axis. Dashed lines at 1 and -1 bound a band, and the dots fill the band "
       "evenly from left to right, densest near the middle and thinner near the edges, never leaving it.")


@figure("t4-ecff-counts", size=(FULL, 2.6), aspect="auto", alt=ALT)
def counts(c):
    c.view(-0.9, 11.0, -1.6, 1.45)
    c.axes(0, 10, -1.25, 1.15, xlabel="p", ylabel="", xticks=[2.5, 5, 7.5, 10],
           xticklabels=["2500", "5000", "7500", "10000"], yticks=[-1, 0, 1], origin=(0, -1.25), over=0.3,
           zero="")
    for y in (-1, 1):
        c.segment((0, y), (10, y), color="muted", width=0.5, dash="dashed")
    for p, r in ROWS:
        c.point((p / 1000, r), r=0.5, color="series1")
    c.label((0, 1.3), r"a_p/(2\sqrt{p})", pos="right")
