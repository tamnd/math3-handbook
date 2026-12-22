"""A7, Chapter 10, fig:dede-local. The spectrum of Z[sqrt(-5)] with a discrete valuation ring over four of its points.

Uniformizers: 1 + sqrt(-5) at P and Q, 1 - sqrt(-5) at Q', and sqrt(-5) at the prime of norm 5. The program computes the
exponent of a prime p = {a + b sqrt(-5) : a = r b mod p} in a number u from the powers of the prime, as lattices, and
checks that each uniformizer has exponent 1. The primes P, Q, Q' have norms 2, 3, 3, and no element has norm 2 or 3.
"""

from mhb.figlib import FULL, figure, tint


def mul(u, w):
    return (u[0] * w[0] - 5 * u[1] * w[1], u[0] * w[1] + u[1] * w[0])


def reduce(vs):
    """A basis (a, 0), (b, c) of the lattice spanned by vs."""
    vs = [list(v) for v in vs if any(v)]
    while sum(1 for v in vs if v[1]) > 1:
        vs.sort(key=lambda v: (v[1] == 0, abs(v[1])))
        for v in vs[1:]:
            if v[1]:
                q = v[1] // vs[0][1]
                v[0], v[1] = v[0] - q * vs[0][0], v[1] - q * vs[0][1]
    last = next(v for v in vs if v[1])
    a = 0
    for v in vs:
        if not v[1]:
            x, y = a, abs(v[0])
            while y:
                x, y = y, x % y
            a = x
    return (a, 0), tuple(last)


def ideal(*gens):
    return reduce([v for g in gens for v in (g, mul(g, (0, 1)))])


def contains(basis, u):
    (a, _), (b, c) = basis
    return u[1] % c == 0 and (u[0] - u[1] // c * b) % a == 0


def exponent(prime, u):
    n, power = 0, ideal((1, 0))
    while True:
        power = ideal(*(mul(x, y) for x in power for y in prime))
        if not contains(power, u):
            return n
        n += 1


PRIMES = {"P": ideal((2, 0), (1, 1)), "Q": ideal((3, 0), (1, 1)), "Q'": ideal((3, 0), (1, -1)), "R5": ideal((0, 1))}
UNIF = {"P": (1, 1), "Q": (1, 1), "Q'": (1, -1), "R5": (0, 1)}
assert all(exponent(PRIMES[n], u) == 1 for n, u in UNIF.items())
assert exponent(PRIMES["P"], (2, 0)) == 2 and exponent(PRIMES["R5"], (10, 0)) == 2
assert [abs(p[0][0] * p[1][1]) for p in PRIMES.values()] == [2, 3, 3, 5]
assert not any(a * a + 5 * b * b in (2, 3) for a in range(3) for b in range(2))

ALT = ("A horizontal line labeled Spec Z[sqrt(-5)] with four filled points P, Q, Q' and (sqrt(-5)), three dots, and a "
       "hollow point 0 at the left end. A dotted line rises from each filled point to a box with a local ring, its "
       "valuation and a uniformizer: 1 + sqrt(-5) for P and for Q, 1 - sqrt(-5) for Q', sqrt(-5) for the last.")

COL = "accent"
SHOW = [("P", "P", r"1 + \sqrt{-5}"), ("Q", "Q", r"1 + \sqrt{-5}"), ("Q'", "Q'", r"1 - \sqrt{-5}"),
        (r"(\sqrt{-5})", r"(\sqrt{-5})", r"\sqrt{-5}")]


@figure("a7-dede-local", size=(FULL, 1.9), alt=ALT)
def local(c):
    c.segment((-1.0, 0), (6.2, 0), color=tint(COL, 0.45), width=2.0)
    c.point((-0.7, 0), "0", pos="below", color=COL, hollow=True, r=2.6)
    c.label((6.55, 0), r"\cdots", pos="center")
    c.label((2.9, -0.55), r"\operatorname{Spec}\mathbb{Z}[\sqrt{-5}]", pos="below", size="footnotesize")
    for k, (name, sub, pi) in enumerate(SHOW):
        x = 0.3 + 1.75 * k
        c.point((x, 0), name, pos="below", color=COL, r=2.4)
        c.segment((x, 0.15), (x, 0.75), color=tint(COL, 0.5), width=0.6, dash="dotted")
        c.rounded_rect(x - 0.78, 0.8, x + 0.78, 2.25, 0.1, color=tint(COL, 0.35), width=0.7)
        c.label((x, 2.0), rf"\mathbb{{Z}}[\sqrt{{-5}}]_{{{sub}}}", pos="center", size="footnotesize")
        c.label((x, 1.53), rf"v_{{{sub}}}", pos="center", size="footnotesize")
        c.label((x, 1.06), rf"\pi = {pi}", pos="center", size="footnotesize")
