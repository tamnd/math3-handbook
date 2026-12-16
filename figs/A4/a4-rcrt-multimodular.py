"""A4, Chapter 7, fig:rcrt-multimodular. A product of two integers computed through four primes.

The numbers a = 1234 and b = 5678 are reduced modulo the primes 97, 101, 103 and 107. In each Z/p the two remainders
are multiplied. The product of the primes, 107972737, exceeds ab = 7006652, so the Chinese remainder theorem gives ab
back from the four products. The program computes the remainders and the products, rebuilds ab from them, and checks
the result against the product of a and b.
"""

from math import prod

from mhb.figlib import FULL, figure

A, B = 1234, 5678
PS = [97, 101, 103, 107]
M = prod(PS)
assert M == 107972737 and M > A * B
ROWS = [(p, A % p, B % p, A * B % p) for p in PS]


def rebuild(rs):
    x = 0
    for p, r in zip(PS, rs):
        mi = M // p
        x += r * mi * pow(mi, -1, p)
    return x % M


assert rebuild([r[3] for r in ROWS]) == A * B == 7006652
assert ROWS == [(97, 70, 52, 51), (101, 22, 22, 80), (103, 101, 13, 77), (107, 57, 7, 78)]

ALT = ("Top: the numbers a = 1234 and b = 5678. Arrows lead down to four boxes, one for each prime 97, 101, 103 and "
       "107. Each box shows the remainders of a and b and their product modulo the prime: 70 times 52 is 51 modulo 97, "
       "22 times 22 is 80 modulo 101, 101 times 13 is 77 modulo 103, and 57 times 7 is 78 modulo 107. Arrows lead from "
       "the four boxes down to ab = 7006652, rebuilt by the Chinese remainder theorem.")

W, GAP = 1.15, 0.22


@figure("a4-rcrt-multimodular", size=(FULL, 2.2), alt=ALT)
def multimodular(c):
    total = 4 * W + 3 * GAP
    mid = total / 2
    c.label((mid, 2.0), r"a = 1234, \quad b = 5678", pos="center", size="footnotesize")
    c.label((mid, -0.95), r"ab = 7006652", pos="center", size="footnotesize")
    for i, (p, ra, rb, rc) in enumerate(ROWS):
        x0 = i * (W + GAP)
        c.rounded_rect(x0, 0.0, x0 + W, 1.2, 0.08, color="accent", width=0.6)
        c.label((x0 + W / 2, 0.95), rf"p = {p}", pos="center", size="scriptsize", color="muted")
        c.label((x0 + W / 2, 0.6), rf"{ra} \cdot {rb}", pos="center", size="footnotesize")
        c.label((x0 + W / 2, 0.25), rf"= {rc}", pos="center", size="footnotesize")
        c.arrow((mid, 1.85), (x0 + W / 2, 1.25), color="muted", width=0.5)
        c.arrow((x0 + W / 2, -0.05), (mid, -0.8), color="muted", width=0.5)
    c.label((total + 0.1, 1.55), "reduce", pos="right", size="scriptsize", color="muted", math=False)
    c.label((total + 0.1, 0.6), "multiply", pos="right", size="scriptsize", color="muted", math=False)
    c.label((total + 0.1, -0.4), "rebuild", pos="right", size="scriptsize", color="muted", math=False)
