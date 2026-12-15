"""D1, Chapter 5, fig:ie-totient-sieve. The numbers 1 to 30 with the multiples of 2, 3 and 5 crossed out.

A multiple of 2 gets a stroke up to the right, a multiple of 3 a stroke down to the right, and a multiple of 5 a
level stroke. The eight numbers left, 1, 7, 11, 13, 17, 19, 23 and 29, are the numbers up to 30 coprime to 30, so
phi(30) = 8 = 30 (1 - 1/2)(1 - 1/3)(1 - 1/5). The method: the program marks the multiples, lists the numbers with
no mark, and checks them against gcd(m, 30) = 1 and against the formula of inclusion and exclusion.
"""

from math import gcd

from mhb.figlib import WIDE, figure, style, tint

N = 30
LEFT = [m for m in range(1, N + 1) if all(m % p for p in (2, 3, 5))]
assert LEFT == [m for m in range(1, N + 1) if gcd(m, N) == 1] == [1, 7, 11, 13, 17, 19, 23, 29]
assert len(LEFT) == N - (15 + 10 + 6) + (5 + 3 + 2) - 1 == 8

S = 0.42           # the side of a cell

ALT = ("Thirty cells in three rows of ten hold the numbers 1 to 30. The even numbers have a stroke up to the right, "
       "the multiples of 3 a stroke down to the right, and the multiples of 5 a level stroke. The eight cells 1, 7, "
       "11, 13, 17, 19, 23 and 29 have no stroke and are shaded.")


@figure("d1-totient-sieve", size=(WIDE, 1.45), alt=ALT)
def sieve(c):
    for m in range(1, N + 1):
        r, q = divmod(m - 1, 10)
        x, y = q * S, -r * S
        c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color="ink", width=style.CTRL,
                  fill=tint("accent", 0.6) if m in LEFT else "white")
        c.label((x + S / 2, y + S / 2), str(m), pos="center", size="footnotesize")
        e = 0.07
        if m % 2 == 0:
            c.segment((x + e, y + e), (x + S - e, y + S - e), color="muted", width=style.VECTOR)
        if m % 3 == 0:
            c.segment((x + e, y + S - e), (x + S - e, y + e), color="muted", width=style.VECTOR)
        if m % 5 == 0:
            c.segment((x + e, y + S / 2), (x + S - e, y + S / 2), color="muted", width=style.VECTOR)
