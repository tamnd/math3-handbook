"""T5, Chapter 8, fig:ldif-exponents. The exponents of the different of totally ramified extensions of Q_2 and Q_3.

The program takes the minimum of n v(i a_i) + i - 1 over i for all valuations of the coefficients of an Eisenstein
polynomial.
"""

import itertools

from mhb.figlib import FULL, figure


def val(p, i):
    k = 0
    while i % p == 0:
        i, k = i // p, k + 1
    return k


def exponents(p, n):
    """The minima for v(a_i) from 1 to 4 for 0 < i < n, and a_n = 1. Larger valuations change nothing here."""
    out = set()
    for vs in itertools.product(range(1, 5), repeat=n - 1):
        terms = [n * (val(p, i) + v) + i - 1 for i, v in zip(range(1, n), vs)]
        out.add(min([*terms, n * val(p, n) + n - 1]))
    return sorted(out)


ROWS = [(2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (3, 4)]
VALUES = {r: exponents(*r) for r in ROWS}
assert VALUES == {(2, 2): [2, 3], (2, 3): [2], (2, 4): [4, 6, 8, 9, 10, 11], (3, 2): [1], (3, 3): [3, 4, 5],
                  (3, 4): [3]}

ALT = ("Six rows of dots over the numbers 0 to 11. For p = 2: degree 2 has 2 and 3, degree 3 has 2, degree 4 has 4, 6, "
       "8, 9, 10 and 11 with hollow dots at 5 and 7. For p = 3: degree 2 has 1, degree 3 has 3, 4 and 5, degree 4 has 3.")


@figure("t5-ldif-exponents", size=(FULL, 2.7), aspect="auto", alt=ALT)
def plot(c):
    c.view(-3.6, 12.0, -1.0, 7.3)
    for d in range(12):
        c.segment((d, 0.1), (d, 6.95), color="light", width=0.5)
        c.label((d, -0.4), str(d), pos="center", size="scriptsize", color="muted", gap=0)
    c.label((11.7, -0.4), "d", pos="center", size="footnotesize", gap=0)
    for k, (p, n) in enumerate(ROWS):
        y = 6.5 - k - (0.5 if p == 3 else 0)
        c.label((-0.6, y), rf"p = {p},\ n = {n}", pos="left", size="footnotesize", gap=0)
        have = VALUES[p, n]
        if n % p == 0:
            top = n - 1 + n * val(p, n)
            assert have[0] == n and have[-1] == top
            c.region([(n - 0.3, y - 0.3), (top + 0.3, y - 0.3), (top + 0.3, y + 0.3), (n - 0.3, y + 0.3)],
                     color="accent")
            for d in range(n, top + 1):
                c.point((d, y), color="accent", hollow=d not in have)
        else:
            assert have == [n - 1]
            c.point((n - 1, y), color="ink")
