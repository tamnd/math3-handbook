"""A7, Chapter 2, fig:lclz-correspondence. The primes of Z that miss S, joined to the primes of S^{-1}Z.

Here S is the set of the integers prime to 6. Top row: the primes (0), (2), (3), (5), (7), (11) of Z. Bottom row: the
primes of S^{-1}Z, which are the extensions of the primes of Z that miss S. The program checks that (p) misses S
exactly when p divides 6, and that (0) misses S.
"""

from math import gcd

from mhb.figlib import WIDE, figure, tint

PRIMES = [0, 2, 3, 5, 7, 11]


def misses(p):
    """(p) misses S when no multiple of p is prime to 6, that is, when gcd(p, 6) > 1 or p = 0."""
    return p == 0 or gcd(p, 6) > 1


KEPT = [p for p in PRIMES if misses(p)]
assert KEPT == [0, 2, 3]
assert all(gcd(p, 6) == 1 for p in PRIMES if p not in KEPT)   # p itself lies in S

ALT = ("Two rows. Top row, labeled Spec Z: dots for (0), (2), (3), (5), (7) and (11). Bottom row, labeled Spec of "
       "S^{-1}Z: dots for (0), (2) and (3), each joined by a line to the dot of the same name above. The dots (5), (7) "
       "and (11) of the top row are hollow, with the note 'meets S'.")

COL = "accent"


@figure("a7-lclz-correspondence", size=(WIDE, 1.5), alt=ALT)
def correspondence(c):
    top = {p: (0.6 + 0.7 * i, 1.0) for i, p in enumerate(PRIMES)}
    bot = {p: (0.6 + 0.7 * i, 0.0) for i, p in enumerate(KEPT)}
    for p in KEPT:
        c.segment(top[p], bot[p], color=tint(COL, 0.5), width=0.7)
    for p, xy in top.items():
        c.point(xy, f"({p})", pos="above", color=COL, hollow=p not in KEPT)
    for p, xy in bot.items():
        c.point(xy, f"({p})", pos="below", color=COL)
    c.label((4.3, 1.0), r"\operatorname{Spec}\mathbb{Z}", pos="right", size="footnotesize")
    c.label((2.3, 0.0), r"\operatorname{Spec} S^{-1}\mathbb{Z}", pos="right", size="footnotesize")
    c.text((3.4, 0.72), "these meet $S$", pos="center", size="footnotesize")
