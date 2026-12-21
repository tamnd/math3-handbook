"""A7, Chapter 1, fig:prsp-chain. The chain (0) < (2) < (2, x) in Spec Z[x], read as closed sets.

Three panels of Mumford's picture: the whole surface V(0), the fibre V(2) over 2, and the closed point V(2, x) on it.
The program checks the chain: Z[x]/(2) = F_2[x] is a domain that is not a field, since x is not a unit modulo 2, and
Z[x]/(2, x) = F_2 is a field. So (2) is prime and not maximal, (2, x) is maximal, and the inclusions are strict.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

# x has no inverse modulo 2: x * g has no constant term, so it is never 1. Coefficients run from degree 0 up.
assert all((0,) + g != (1,) + (0,) * len(g) for g in product((0, 1), repeat=3))
# F_2 = Z[x]/(2, x) is a field: its only nonzero element 1 is a unit.
assert [a for a in range(2) if any(a * b % 2 == 1 for b in range(2))] == [1]
PRIMES = [2, 3, 5]
X = {2: 0.9, 3: 1.6, 5: 2.3}
Y0, Y1, YX = 0.5, 2.0, 1.1

ALT = ("Three copies of a small picture of Spec Z[x]: a bottom line with the primes 2, 3 and 5 and a vertical fibre "
       "over each, with the fibre over (0) dashed at the left. Left: everything is shaded, labeled V(0). Middle: only "
       "the fibre over 2 is drawn strong, labeled V(2). Right: only a dot on the fibre over 2, labeled V(2, x).")

COL = "accent"


def base(c):
    c.segment((0.0, 0.2), (2.7, 0.2), color=tint(COL, 0.45), width=2.0)
    c.segment((0.3, Y0), (0.3, Y1), color=tint(COL, 0.6), width=1.0, dash="dashed")
    for p, x in X.items():
        c.segment((x, Y0), (x, Y1), color=tint(COL, 0.6), width=1.0)
        c.label((x, 0.2), str(p), pos="below", size="footnotesize")


@figure("a7-prsp-chain", size=(FULL, 1.8), panels=3, alt=ALT)
def chain(whole, fibre, point):
    for c, name in ((whole, "V(0)"), (fibre, "V(2)"), (point, "V(2, x)")):
        base(c)
        c.label((1.35, -0.25), name, pos="below", size="footnotesize")
    whole.region([(0.15, Y0 - 0.05), (2.55, Y0 - 0.05), (2.55, Y1 + 0.05), (0.15, Y1 + 0.05)], color=COL, k=0.7)
    fibre.curve([(X[2], Y0), (X[2], Y1)], color=COL, width=2.0)
    point.point((X[2], YX), color=COL, r=2.4)
