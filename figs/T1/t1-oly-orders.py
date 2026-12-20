"""T1, Chapter 12, fig:oly-orders. The order of 2 modulo the odd primes p < 200.

For each odd prime p < 200 the program computes the order of 2 modulo p and plots it against p. The order divides
p - 1, so every point lies on a line through the origin of slope 1/1, 1/2, 1/3, ... below the line ord = p - 1. The
points on that line are the primes for which 2 is a primitive root; the program checks that there are 22 of them
among the 45 odd primes below 200, and that the smallest orders are 2, for p = 3, and 3, for p = 7.
"""

from mhb.figlib import FULL, figure

PRIMES = [p for p in range(3, 200) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def order2(p):
    k, x = 1, 2 % p
    while x != 1:
        x, k = x * 2 % p, k + 1
    return k


ORD = {p: order2(p) for p in PRIMES}
assert all((p - 1) % o == 0 for p, o in ORD.items())
FULLP = [p for p in PRIMES if ORD[p] == p - 1]
assert len(PRIMES) == 45 and len(FULLP) == 22 and ORD[3] == 2 and ORD[7] == 3
assert sorted(ORD.values())[:2] == [2, 3]

ALT = ("A scatter plot of the order of 2 modulo p against the odd primes p below 200. Many points lie on the line "
       "order = p - 1, drawn solid; others lie on the dashed lines (p - 1)/2, (p - 1)/3 and lower. The point for "
       "p = 127, with order 7, sits near the bottom.")


@figure("t1-oly-orders", size=(FULL * 0.8, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, 200, 0, 200, xlabel="p", ylabel=r"\operatorname{ord}_p(2)", xticks=[50, 100, 150, 200],
           yticks=[50, 100, 150, 200], over=6)
    c.segment((1, 0), (200, 199), color="series1", width=0.5)
    for k in (2, 3):
        c.segment((1, 0), (200, 199 / k), color="muted", width=0.4, dash="dashed")
    for p, o in ORD.items():
        c.point((p, o), color="series1" if o == p - 1 else "series2", r=1.2)
    for p in (7, 31, 73, 127):
        c.label((p, ORD[p]), str(p), pos="below right" if p == 7 else "right", size="tiny", math=False, color="series2")
    c.label((200, 199), "p - 1", pos="right", size="tiny", math=False, color="series1")
    c.label((200, 99.5), "(p - 1)/2", pos="right", size="tiny", math=False, color="muted")
