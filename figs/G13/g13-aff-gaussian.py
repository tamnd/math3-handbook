"""G13, Chapter 2, fig:aff-gaussian. The fibres of Spec Z[i] -> Spec Z over the primes up to 29.

The program finds the zeros of x^2 + 1 modulo p and writes p = a^2 + b^2 when there are two. It checks that the number of
points is given by p modulo 4 and that the degrees with multiplicity add up to 2 in each fibre.
"""

from mhb.figlib import FULL, figure, tint

PRIMES = [p for p in range(2, 30) if all(p % d for d in range(2, p))]
ROOTS = {p: [r for r in range(p) if (r * r + 1) % p == 0] for p in PRIMES}
SPLIT = [p for p in PRIMES if len(ROOTS[p]) == 2]
INERT = [p for p in PRIMES if not ROOTS[p]]
assert len(PRIMES) == 10 and SPLIT == [5, 13, 17, 29] and INERT == [3, 7, 11, 19, 23] and ROOTS[2] == [1]
assert all(p % 4 == 1 for p in SPLIT) and all(p % 4 == 3 for p in INERT)
NORM = {p: next((a, b) for a in range(1, 6) for b in range(1, a) if a * a + b * b == p) for p in SPLIT}
assert NORM == {5: (2, 1), 13: (3, 2), 17: (4, 1), 29: (5, 2)}
FIBRE = {p: [(1, 1), (1, 1)] if p in SPLIT else [(2, 1)] if p in INERT else [(1, 2)] for p in PRIMES}   # (degree, mult.)
assert all(sum(d * m for d, m in f) == 2 for f in FIBRE.values())

ALT = ("A horizontal line, Spec Z, with the primes from 2 to 29 and the point (0) at the right end. Over each prime stands its "
       "fibre in Spec Z[i]. Over 2 there is one dot with a ring around it. Over 3, 7, 11, 19 and 23 there is one large "
       "hollow dot. Over 5, 13, 17 and 29 there are two dots, with the names 2 +- i, 3 +- 2i, 4 +- i and 5 +- 2i.")


def name(p):
    if p == 2:
        return "1 + i"
    if p in INERT:
        return str(p)
    a, b = NORM[p]
    return rf"{a} \pm {'' if b == 1 else b}i"


@figure("g13-aff-gaussian", size=(FULL, 1.95), alt=ALT)
def gaussian(c):
    step = 1.05
    end = step * len(PRIMES)
    c.segment((-0.5, 0), (end, 0), color=tint("accent", 0.4), width=2.0)
    c.label((end + 0.1, 0), "(0)", pos="right", size="footnotesize")
    for i, p in enumerate(PRIMES):
        x = i * step
        c.point((x, 0), str(p), pos="below", color="accent", size="footnotesize")
        c.segment((x, 0.35), (x, 2.35), color=tint("accent", 0.7), width=0.6)
        c.label((x, 2.35), name(p), pos="above", size="scriptsize")
        if p in SPLIT:
            c.point((x, 1.85), color="ink")
            c.point((x, 0.85), color="ink")
        elif p in INERT:
            c.point((x, 1.35), color="ink", hollow=True, r=3.2)
        else:
            c.point((x, 1.35), color="ink")
            c.circle((x, 1.35), 0.17, color="ink", width=0.7)
