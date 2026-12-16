"""A4, Chapter 4, fig:ufd-split-inert. How the primes p < 50 of Z factor in Z[i].

The prime 2 is -i(1 + i)^2. Each prime p = 1 (mod 4) is (a + bi)(a - bi) with a > b > 0. Each prime p = 3 (mod 4) stays
prime. The program finds a and b by search, checks each product, and checks that no p = 3 (mod 4) is a sum of two
squares.
"""

from mhb.figlib import FULL, figure

PRIMES = [p for p in range(2, 50) if all(p % k for k in range(2, p))]
SPLIT = [p for p in PRIMES if p % 4 == 1]
INERT = [p for p in PRIMES if p % 4 == 3]
assert SPLIT == [5, 13, 17, 29, 37, 41] and len(INERT) == 8
assert -1j * (1 + 1j) ** 2 == 2


def two_squares(p):
    return [(a, b) for a in range(1, p) for b in range(1, a) if a * a + b * b == p]


AB = {}
for p in SPLIT:
    (a, b), = two_squares(p)
    assert complex(a, b) * complex(a, -b) == p
    AB[p] = (a, b)
for p in INERT:
    assert not any(a * a + b * b == p for a in range(p) for b in range(p))

ALT = ("Three rows. Top row, labelled ramified: 2, joined by a line to (1 + i) squared. Middle row, labelled split: "
       "the primes 5, 13, 17, 29, 37 and 41, each joined by two lines to its factors below it, for example 5 to 2 + i "
       "and 2 - i, and 41 to 5 + 4i and 5 - 4i. Bottom row, labelled inert: the primes 3, 7, 11, 19, 23, 31, 43 and "
       "47, with no lines.")


@figure("a4-ufd-split-inert", size=(FULL, 2.4), alt=ALT)
def split_inert(c):
    X0, DX, W = 2.6, 2.2, 0.62
    c.text((0, 4.6), "ramified", pos="right", size="footnotesize", color="muted")
    c.segment((X0, 4.45), (X0, 3.95), color="muted", width=0.5)
    c.label((X0, 4.6), "2", size="footnotesize")
    c.label((X0, 3.75), "(1 + i)^2", size="scriptsize", color="accent")
    c.text((0, 2.8), "split", pos="right", size="footnotesize", color="muted")
    for k, p in enumerate(SPLIT):
        x = X0 + DX * k
        a, b = AB[p]
        c.label((x, 2.8), str(p), size="footnotesize")
        for s, sign in ((-1, "+"), (1, "-")):
            c.segment((x, 2.62), (x + s * W, 2.12), color="muted", width=0.5)
            c.label((x + s * W, 1.95), f"{a}{sign}{'' if b == 1 else b}i", size="scriptsize", color="accent")
    c.text((0, 0.8), "inert", pos="right", size="footnotesize", color="muted")
    for k, p in enumerate(INERT):
        c.label((X0 + 1.55 * k, 0.8), str(p), size="footnotesize", color="accent")
