"""A3, Chapter 9, fig:jh-s4-series. The composition series S_4 > A_4 > V > <(1 2)(3 4)> > {e}.

The program builds S_4 as permutations of 0..3, forms the four subgroups, checks that each is normal in the one
before it, and checks the orders 24, 12, 4, 2, 1 and the factor orders 2, 3, 2, 2. It also checks that
<(1 2)(3 4)> is not normal in S_4, so the series is subnormal and not a series of normal subgroups of S_4.
"""

from itertools import permutations

from mhb.figlib import FULL, figure


def mul(p, q):                      # first q, then p
    return tuple(p[q[i]] for i in range(4))


def inv(p):
    r = [0] * 4
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def sign(p):
    s = 1
    for i in range(4):
        for j in range(i + 1, 4):
            if p[i] > p[j]:
                s = -s
    return s


S4 = set(permutations(range(4)))
A4 = {p for p in S4 if sign(p) == 1}
V = {(0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)}
C2 = {(0, 1, 2, 3), (1, 0, 3, 2)}
E = {(0, 1, 2, 3)}
CHAIN = [S4, A4, V, C2, E]


def normal_in(k, n):
    return n <= k and all(mul(mul(x, y), inv(x)) in n for x in k for y in n)


assert [len(h) for h in CHAIN] == [24, 12, 4, 2, 1]
assert all(normal_in(CHAIN[i], CHAIN[i + 1]) for i in range(4))
assert not normal_in(S4, C2) and normal_in(S4, V)
FACT = [len(CHAIN[i]) // len(CHAIN[i + 1]) for i in range(4)]
assert FACT == [2, 3, 2, 2]

NAMES = [r"S_4", r"A_4", r"V", r"\langle (1\,2)(3\,4)\rangle", r"\{e\}"]
ALT = ("Five dots in a row joined by lines: S_4 of order 24, A_4 of order 12, V of order 4, the subgroup generated "
       "by (1 2)(3 4) of order 2, and the trivial group. The lines carry the factors Z/2, Z/3, Z/2 and Z/2.")


@figure("a3-jh-s4-series", size=(FULL, 1.0), alt=ALT)
def s4(c):
    xs = [0, 1.4, 2.8, 4.2, 5.6]
    for i in range(4):
        c.segment((xs[i], 0), (xs[i + 1], 0), color="series1", width=1.4)
        c.label(((xs[i] + xs[i + 1]) / 2, 0), rf"\mathbb{{Z}}/{FACT[i]}", pos="above", size="footnotesize",
                color="series1")
    for x, n, h in zip(xs, NAMES, CHAIN):
        c.point((x, 0), color="ink", r=2.0)
        c.label((x, 0), n, pos="below", size="footnotesize", gap=4)
        c.label((x, -0.42), rf"{len(h)}", pos="below", size="scriptsize", color="muted")
