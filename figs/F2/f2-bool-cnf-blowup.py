"""F2, Chapter 2, fig:bool-cnf-blowup. The 2n literals of phi_n = (p_1 and q_1) or ... or (p_n and q_n) against the 2^n
clauses of its CNF, for n from 1 to 10, on a log scale.

The program builds the CNF by distribution and checks that it has 2^n clauses. For n up to 4 it also checks by brute
force that the CNF is equivalent to phi_n and that no clause can lose a literal, so no clause is redundant.
"""

import itertools
import math

from mhb.figlib import HALF, figure


def phi(n, v):
    return any(v[f"p{i}"] and v[f"q{i}"] for i in range(n))


def cnf(n):
    """One clause for each choice of p_i or q_i in each disjunct."""
    return [frozenset(f"{c}{i}" for i, c in enumerate(ch)) for ch in itertools.product("pq", repeat=n)]


def assignments(n):
    names = [f"{c}{i}" for i in range(n) for c in "pq"]
    for bits in itertools.product((0, 1), repeat=len(names)):
        yield dict(zip(names, bits))


for n in range(1, 11):
    assert len(set(cnf(n))) == 2 ** n
for n in range(1, 5):
    cs = cnf(n)
    for v in assignments(n):
        assert phi(n, v) == all(any(v[x] for x in c) for c in cs)
    for c in cs:
        for x in c:
            # the clause without x does not follow from phi_n
            assert any(phi(n, v) and not any(v[y] for y in c - {x}) for v in assignments(n))

NS = list(range(1, 11))
LITS = [2 * n for n in NS]
CLAUSES = [2 ** n for n in NS]

ALT = ("A graph with n from 1 to 10 on the horizontal axis and a logarithmic vertical axis from 1 to 1000 and more. "
       "One line of points, the 2n literals of the formula, rises slowly from 2 to 20. The other line, the 2 to the n "
       "clauses of the CNF, rises from 2 to 1024 as a straight line on the log scale.")


@figure("f2-bool-cnf-blowup", size=(HALF, 2.1), alt=ALT)
def blowup(c):
    W, H, top = 5.0, 4.0, 3.2

    def m(n, y):
        return ((n - 1) / 9 * W, math.log10(y) / top * H)

    c.segment((0, 0), (W, 0), color="ink", width=0.5)
    c.segment((0, 0), (0, H), color="ink", width=0.5)
    for k in (0, 1, 2, 3):
        y = m(1, 10 ** k)[1]
        c.segment((0, y), (W, y), color="light", width=0.4)
        c.label((-0.1, y), f"10^{{{k}}}", pos="left", color="muted", size="footnotesize")
    for n in (1, 4, 7, 10):
        c.label((m(n, 1)[0], -0.1), str(n), pos="below", color="muted", size="footnotesize")
    c.label((W / 2, -0.75), "n", pos="center")
    c.polyline([m(n, r) for n, r in zip(NS, LITS)], color="ink", width=0.8)
    c.polyline([m(n, f) for n, f in zip(NS, CLAUSES)], color="accent", width=1.2)
    for n, r, f in zip(NS, LITS, CLAUSES):
        c.point(m(n, r), color="ink")
        c.point(m(n, f), color="accent")
    x, y = m(9, 18)
    c.label((x, y - 0.35), "2n", pos="center")
    x, y = m(6.5, 2 ** 6.5)
    c.label((x - 0.35, y + 0.3), "2^n", pos="center", color="accent")
