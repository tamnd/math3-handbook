"""A6, Chapter 7, fig:injf-local. Z/60 and Q/Z seen at the primes 2, 3, 5, 7 and 11.

The primes sit on a line. Above each prime p is (Z/60)_(p) = Z/p^e, where p^e is the power of p in 60, or 0, in
grey. Below each is (Q/Z)_(p), the Prüfer group Z(p^inf). The program computes the exponents.
"""

from mhb.figlib import FULL, figure

PRIMES = [2, 3, 5, 7, 11]


def part(n, p):
    q = 1
    while n % p == 0:
        q, n = q * p, n // p
    return q


LOC = [part(60, p) for p in PRIMES]
assert LOC == [4, 3, 5, 1, 1]
assert LOC[0] * LOC[1] * LOC[2] == 60

ALT = ("A horizontal line with the primes 2, 3, 5, 7 and 11 marked on it. Above them, in a row labelled Z mod 60: "
       "Z mod 4, Z mod 3, Z mod 5, and 0 in grey at 7 and 11. Below them, in a row labelled Q mod Z: the Prüfer "
       "groups Z of 2 to the infinity, Z of 3 to the infinity, and so on up to 11.")

XS = [1.0 * i for i in range(len(PRIMES))]


@figure("a6-injf-local", size=(FULL, 1.6), alt=ALT)
def local(c):
    c.segment((-0.4, 0.0), (XS[-1] + 0.6, 0.0), color="muted", width=0.6)
    c.label((-0.6, 0.0), r"p", pos="left", size="footnotesize", color="muted")
    c.label((-0.6, 0.8), r"(\mathbb{Z}/60)_{(p)}", pos="left", size="footnotesize")
    c.label((-0.6, -0.8), r"(\mathbb{Q}/\mathbb{Z})_{(p)}", pos="left", size="footnotesize")
    for x, p, q in zip(XS, PRIMES, LOC):
        c.point((x, 0.0), r=1.8)
        c.label((x, 0.0), str(p), pos="below right", size="scriptsize")
        c.helper((x, 0.15), (x, 0.6))
        c.helper((x, -0.25), (x, -0.6))
        if q > 1:
            c.label((x, 0.8), rf"\mathbb{{Z}}/{q}", pos="center", size="footnotesize", color="accent")
        else:
            c.label((x, 0.8), "0", pos="center", size="footnotesize", color="muted")
        c.label((x, -0.8), rf"\mathbb{{Z}}({p}^\infty)", pos="center", size="footnotesize")
