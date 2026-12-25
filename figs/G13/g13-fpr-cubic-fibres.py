"""G13, Chapter 4, fig:fpr-cubic-fibres. The fibres of Spec Z[x]/(x^3 - x - 1) over the prime numbers to 59.

The program finds the roots of x^3 - x - 1 modulo p and their multiplicities. The part without roots has the degree 0, 2 or
3, and a polynomial of degree 2 or 3 without a root is irreducible.
"""

from mhb.figlib import FULL, figure, tint

PRIMES = [p for p in range(2, 60) if all(p % q for q in range(2, p))]


def fibre(p):
    """The roots with multiplicity, and the degree of the part without roots."""
    roots = {}
    for r in range(p):
        if (r**3 - r - 1) % p == 0:
            m = 1
            if (3 * r * r - 1) % p == 0:
                m = 2 if (6 * r) % p else 3
            roots[r] = m
    return roots, 3 - sum(roots.values())


FIBRES = {p: fibre(p) for p in PRIMES}
assert all(FIBRES[p] == ({}, 3) for p in (2, 3, 13, 29, 31, 41, 47))
assert all(len(FIBRES[p][0]) == 1 and FIBRES[p][1] == 2 for p in (5, 7, 11, 17, 19, 37, 43, 53))
assert FIBRES[23] == ({3: 1, 10: 2}, 0) and FIBRES[59] == ({4: 1, 13: 1, 42: 1}, 0)

LOW = -1.0
ALT = ("A horizontal line with the prime numbers from 2 to 59, and above each prime the points of its fibre. Over 2, 3, 13, 29, 31, 41 and 47 "
       "there is one ring with the number 3. Over 5, 7, 11, 17, 19, 37, 43 and 53 there is a small dot and a ring with the number "
       "2. Over 23 there are two small dots, and one of them has a disc around it. Over 59 there are three small dots.")


@figure("g13-fpr-cubic-fibres", size=(FULL, 1.75), alt=ALT)
def cubic(c):
    c.segment((-0.6, LOW), (len(PRIMES) - 0.4, LOW), color="ink", width=1.0)
    for i, p in enumerate(PRIMES):
        roots, d = FIBRES[p]
        c.segment((i, LOW), (i, 2.45), color="light", width=0.5, dash="dashed")
        c.point((i, LOW), color="ink", r=1.8)
        c.label((i, LOW), str(p), pos="below", size="footnotesize", gap=6)
        items = [(m, 1) for m in sorted(roots.values())] + ([(1, d)] if d else [])
        ys = {1: (1.0,), 2: (0.3, 1.7), 3: (0.0, 1.0, 2.0)}[len(items)]
        for y, (m, e) in zip(ys, items):
            if e > 1:
                c.point((i, y), color="accent", hollow=True, r=5.6 if e == 2 else 6.8)
                c.label((i, y), str(e), pos="center", size="scriptsize", color="accent")
                continue
            if m > 1:
                c.circle((i, y), 0.3, color="accent", width=0.6, fill=tint("accent", 0.75))
            c.point((i, y), color="ink", r=2.0)
    c.label((-0.6, LOW), r"\operatorname{Spec}\mathbb{Z}", pos="left", size="footnotesize", gap=5)
