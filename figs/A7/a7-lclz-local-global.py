"""A7, Chapter 2, fig:lclz-local-global. Multiplication by 6 on Z, seen one prime at a time.

At a prime p not dividing 6, the map is multiplication by a unit of Z_(p), so it is bijective. At 2 and 3 it is
injective and not onto, since 1 is not in 6Z_(p). The program checks this, and that the map is injective on Z and
not onto, as the local test predicts.
"""

from mhb.figlib import WIDE, figure, tint

PRIMES = [2, 3, 5, 7, 11, 13]
INJ = {p: True for p in PRIMES}   # Z_(p) is a domain and 6 != 0
ONTO = {p: 6 % p != 0 for p in PRIMES}   # 6 is a unit of Z_(p) exactly when p does not divide 6
assert [p for p in PRIMES if not ONTO[p]] == [2, 3]
assert all(6 * a != 0 for a in range(1, 50))   # injective on Z
assert all(6 * a != 1 for a in range(-50, 50))   # 1 is not hit, so not onto, as at 2 and 3

ALT = ("A table drawn on a line of primes 2, 3, 5, 7, 11 and 13. In the row 'injective' every prime has a filled dot. "
       "In the row 'onto' the primes 5, 7, 11 and 13 have filled dots and the primes 2 and 3 have hollow dots.")

COL = "accent"


@figure("a7-lclz-local-global", size=(WIDE, 1.4), alt=ALT)
def local_global(c):
    xs = {p: 1.6 + 0.65 * i for i, p in enumerate(PRIMES)}
    for p, x in xs.items():
        c.label((x, 0.0), f"({p})", pos="center", size="footnotesize")
        c.point((x, 0.9), color=COL, hollow=not INJ[p])
        c.point((x, 0.5), color=COL, hollow=not ONTO[p])
    c.text((1.2, 0.9), "injective at $p$", pos="left", size="footnotesize")
    c.text((1.2, 0.5), "onto at $p$", pos="left", size="footnotesize")
    c.segment((1.3, 0.22), (xs[13] + 0.3, 0.22), color="muted", width=0.4)
