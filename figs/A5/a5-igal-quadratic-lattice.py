"""A5, Chapter 12, fig:igal-quadratic-lattice. The quadratic subfields of Q(sqrt 2, sqrt 3, sqrt 5).

Gal(Q(sqrt 2, sqrt 3, sqrt 5)/Q) is (Z/2)^3, written as sign vectors (e1, e2, e3) with e_i = +1 or -1 the sign of sqrt p_i for p = 2, 3, 5. The field
Q(sqrt d) for squarefree d | 30 is fixed by the signs whose product over the primes dividing d is 1. The seven boxes
hold the seven d > 1 with the condition. The program checks that each condition cuts out exactly half of the 8 sign
vectors and that the seven subgroups are distinct.
"""

import itertools

from mhb.figlib import figure

PRIMES = (2, 3, 5)
DS = [2, 3, 5, 6, 10, 15, 30]
COND = {
    2: r"\varepsilon_1 = 1", 3: r"\varepsilon_2 = 1", 5: r"\varepsilon_3 = 1",
    6: r"\varepsilon_1 = \varepsilon_2", 10: r"\varepsilon_1 = \varepsilon_3", 15: r"\varepsilon_2 = \varepsilon_3",
    30: r"\varepsilon_1\varepsilon_2\varepsilon_3 = 1",
}
SIGNS = list(itertools.product((1, -1), repeat=3))


def fixes(d, s):
    prod = 1
    for p, e in zip(PRIMES, s):
        if d % p == 0:
            prod *= e
    return prod == 1


SUBS = {d: frozenset(s for s in SIGNS if fixes(d, s)) for d in DS}
assert all(len(h) == 4 for h in SUBS.values())
assert len(set(SUBS.values())) == 7
assert all((1, 1, 1) in h for h in SUBS.values())

XS = [-3.0 + i for i in range(7)]
YM, W = 1.0, 0.47

ALT = ("A lattice with Q at the bottom and Q of root 2, root 3, root 5 at the top. In the middle are seven boxes, "
       "one for each d in 2, 3, 5, 6, 10, 15, 30, each holding the field Q of root d and below it the condition on "
       "the signs that defines its subgroup, such as epsilon 2 equals epsilon 3 for d equal to 6. Each box is joined "
       "to the bottom and to the top.")


@figure("a5-igal-quadratic-lattice", size=(5.3, 2.4), alt=ALT)
def lattice(c):
    for x in XS:
        c.segment((0.0, 0.17), (x, YM - 0.3), color="ink", width=0.5)
        c.segment((x, YM + 0.3), (0.0, 2.0 - 0.17), color="ink", width=0.5)
    c.rounded_rect(-0.35, -0.17, 0.35, 0.17, 0.07, color="ink", width=0.6, fill="white")
    c.label((0.0, 0.0), r"\mathbb{Q}", pos="center", size="footnotesize")
    c.rounded_rect(-1.05, 1.83, 1.05, 2.17, 0.07, color="ink", width=0.6, fill="white")
    c.label((0.0, 2.0), r"\mathbb{Q}(\sqrt{2}, \sqrt{3}, \sqrt{5})", pos="center", size="footnotesize")
    for x, d in zip(XS, DS):
        c.rounded_rect(x - W, YM - 0.3, x + W, YM + 0.3, 0.07, color="ink", width=0.6, fill="white")
        c.label((x, YM + 0.12), r"\mathbb{Q}(\sqrt{%d})" % d, pos="center", size="footnotesize")
        c.label((x, YM - 0.14), COND[d], pos="center", size="scriptsize", color="accent")
    c.view(-3.55, 3.55, -0.3, 2.3)
