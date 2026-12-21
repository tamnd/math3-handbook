"""A7, Chapter 2, fig:lclz-nakayama. How many generators M_(p) needs, for M the cokernel of a 2 x 3 integer matrix.

M = Z^2 / (columns of A) with A = [[2, 4, 0], [2, 14, 10]]. Its Fitting ideals are Fitt_0 = (20), the 2 x 2 minors,
and Fitt_1 = (2), the entries. By Nakayama's lemma M_(p) needs 2 - rank(A mod p) generators. The program computes the
minors and the ranks, and checks that M_(p) needs at most j generators exactly when p does not divide Fitt_j.
"""

from math import gcd

from mhb.figlib import WIDE, figure, tint

A = [[2, 4, 0], [2, 14, 10]]
MINORS = [A[0][i] * A[1][j] - A[0][j] * A[1][i] for i, j in ((0, 1), (0, 2), (1, 2))]
assert MINORS == [20, 20, 40]
FITT0 = gcd(*MINORS)
FITT1 = gcd(*(abs(v) for row in A for v in row))
assert (FITT0, FITT1) == (20, 2)


def rank_mod(p):
    rows = [[v % p for v in row] for row in A]
    if all(v == 0 for row in rows for v in row):
        return 0
    det = [(rows[0][i] * rows[1][j] - rows[0][j] * rows[1][i]) % p for i, j in ((0, 1), (0, 2), (1, 2))]
    return 2 if any(det) else 1


PRIMES = [2, 3, 5, 7, 11, 13]
MU = {p: 2 - rank_mod(p) for p in PRIMES}
assert MU == {2: 2, 3: 0, 5: 1, 7: 0, 11: 0, 13: 0}
FITT = {0: FITT0, 1: FITT1, 2: 1}
assert all((MU[p] <= j) == (FITT[j] % p != 0) for p in PRIMES for j in (0, 1, 2))

ALT = ("A horizontal line, Spec Z, with dots at 2, 3, 5, 7, 11 and 13. Above each dot stands a column of dots, one for "
       "each generator that the localization of M needs there: two dots over 2, one dot over 5, none over the others. "
       "The two dots over 2 are labeled V(Fitt_1). Short bars under 2 and under 5 mark V(Fitt_0), with the label at the left.")

V_FITT0 = [p for p in PRIMES if FITT0 % p == 0]
assert V_FITT0 == [2, 5]

COL = "accent"


@figure("a7-lclz-nakayama", size=(WIDE, 1.7), alt=ALT)
def nakayama(c):
    xs = {p: 0.5 + 0.8 * i for i, p in enumerate(PRIMES)}
    c.segment((0.1, 0.0), (4.9, 0.0), color=tint(COL, 0.45), width=2.0)
    c.label((4.9, 0.0), r"\operatorname{Spec}\mathbb{Z}", pos="right", size="footnotesize")
    for p, x in xs.items():
        c.point((x, 0.0), str(p), pos="below", color=COL)
        for k in range(MU[p]):
            c.point((x, 0.4 + 0.35 * k), color=COL, r=2.4)
        c.label((x, 1.25), str(MU[p]), pos="center", size="scriptsize", color="muted")
    c.text((0.1, 1.25), "generators:", pos="left", size="scriptsize")
    c.label((xs[2] - 0.15, 0.575), r"V(\operatorname{Fitt}_1)", pos="left", size="scriptsize")
    for p in V_FITT0:
        c.segment((xs[p] - 0.15, -0.55), (xs[p] + 0.15, -0.55), color="ink", width=0.6)
    c.label((xs[2] - 0.2, -0.55), r"V(\operatorname{Fitt}_0)", pos="left", size="scriptsize")
