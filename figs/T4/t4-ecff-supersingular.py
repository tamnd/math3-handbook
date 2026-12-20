"""T4, Chapter 6, fig:ecff-supersingular.

The trace a_p = p + 1 - #E(F_p) of y^2 = x^3 - x for the 45 odd primes p < 200, between the curves
a = +-2 sqrt(p) of Hasse's bound. The program counts points with the Legendre symbol, checks that the 24 primes
p = 3 mod 4 give a_p = 0 and the 21 primes p = 1 mod 4 give a_p != 0, and that every |a_p| < 2 sqrt(p).
"""

from math import sqrt

from mhb.figlib import FULL, figure

PRIMES = [p for p in range(3, 200) if all(p % d for d in range(2, int(p ** 0.5) + 1))]


def trace(p):
    sq = [0] * p
    for y in range(p):
        sq[y * y % p] += 1
    return p + 1 - (1 + sum(sq[(x ** 3 - x) % p] for x in range(p)))


AP = {p: trace(p) for p in PRIMES}
assert len(PRIMES) == 45
THREE = [p for p in PRIMES if p % 4 == 3]
ONE = [p for p in PRIMES if p % 4 == 1]
assert len(THREE) == 24 and len(ONE) == 21
assert all(AP[p] == 0 for p in THREE) and all(AP[p] != 0 for p in ONE)
assert all(abs(AP[p]) < 2 * sqrt(p) for p in PRIMES)
assert AP[5] == -2 and AP[13] == 6 and AP[17] == 2

ALT = ("A scatter plot of a_p against p for odd primes p below 200, between the curves a = 2 sqrt(p) and "
       "a = -2 sqrt(p), which open to the right and reach about plus or minus 28 at p = 200. Hollow dots sit on "
       "the axis a = 0 for the primes 3 mod 4. Filled dots for the primes 1 mod 4 lie above and below the axis, "
       "spread between the curves.")


@figure("t4-ecff-supersingular", size=(FULL * 0.9, 2.6), aspect="auto", alt=ALT)
def supersingular(c):
    c.view(-22, 238, -34, 34)
    c.axes(0, 220, -30, 30, xlabel="p", ylabel="a_p", xticks=[50, 100, 150, 200], yticks=[-20, -10, 10, 20],
           over=3, zero="")
    for s in (1, -1):
        c.function(lambda x, s=s: s * 2 * sqrt(x), 0, 200, n=200, color="muted", width=0.6)
    c.label((200, 2 * sqrt(200)), r"2\sqrt{p}", pos="above left", color="muted", size="small")
    c.label((200, -2 * sqrt(200)), r"-2\sqrt{p}", pos="below left", color="muted", size="small")
    for p in THREE:
        c.point((p, 0), color="series2", hollow=True, r=1.4)
    for p in ONE:
        c.point((p, AP[p]), color="series1", r=1.5)
