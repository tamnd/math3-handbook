"""A8, Chapter 8, fig:symr-young-lattice. Young's lattice from the empty diagram to the partitions of 5.

The program lists the partitions of n = 0, ..., 5, joins mu to lambda when the diagram of lambda is the diagram of mu
plus one box, and computes f^lambda by the recurrence f^lambda = sum of f^mu over the mu below lambda. It counts the
fillings of each diagram with increasing rows and columns by brute force and checks that they are f^lambda. It checks
that f^lambda' = f^lambda, that the values for n = 5 are 1, 4, 5, 6, 5, 4, 1, and that the sum of their squares is 120.
"""

import itertools

from mhb.figlib import FULL, figure, tint

M = 5


def partitions(n, m=None):
    m = n if m is None else m
    if n == 0:
        return [()]
    return [(k,) + r for k in range(min(n, m), 0, -1) for r in partitions(n - k, k)]


def conjugate(lam):
    return tuple(sum(1 for x in lam if x > j) for j in range(lam[0])) if lam else ()


def below(lam):
    out = []
    for i in range(len(lam)):
        if i == len(lam) - 1 or lam[i] > lam[i + 1]:
            mu = list(lam)
            mu[i] -= 1
            out.append(tuple(x for x in mu if x))
    return out


def standard(lam):
    cells = [(i, j) for i, r in enumerate(lam) for j in range(r)]
    tot = 0
    for p in itertools.permutations(range(len(cells))):
        val = dict(zip(cells, p))
        if all(val[(i, j)] < val[(i, j + 1)] for (i, j) in cells if (i, j + 1) in val) and \
                all(val[(i, j)] < val[(i + 1, j)] for (i, j) in cells if (i + 1, j) in val):
            tot += 1
    return tot


LEVELS = [partitions(n) for n in range(M + 1)]
F = {(): 1}
for n in range(1, M + 1):
    for lam in LEVELS[n]:
        F[lam] = sum(F[mu] for mu in below(lam))
assert all(F[lam] == standard(lam) for n in range(1, M + 1) for lam in LEVELS[n])
assert all(F[conjugate(lam)] == F[lam] for lam in F)
assert [F[lam] for lam in LEVELS[5]] == [1, 4, 5, 6, 5, 4, 1] and sum(F[lam] ** 2 for lam in LEVELS[5]) == 120
EDGES = [(mu, lam) for n in range(1, M + 1) for lam in LEVELS[n] for mu in below(lam)]
assert [sum(1 for e in EDGES if sum(e[1]) == n) for n in range(1, M + 1)] == [1, 2, 4, 7, 12]

B = 0.17
STEP = 1.75
DX = 1.95
POS = {}
for n, row in enumerate(LEVELS):
    for k, lam in enumerate(row):
        POS[lam] = ((k - (len(row) - 1) / 2) * DX, n * STEP)


def width(lam):
    return (lam[0] if lam else 1) * B


def height(lam):
    return max(len(lam), 1) * B


ALT = ("Six levels of small Young diagrams, from the empty diagram at the bottom to the seven partitions of 5 at the "
       "top, with edges between diagrams that differ by one box. The numbers f next to the diagrams are 1; 1; 1, 1; "
       "1, 2, 1; 1, 3, 2, 3, 1; and 1, 4, 5, 6, 5, 4, 1.")


@figure("a8-symr-young-lattice", size=(FULL, 3.5), alt=ALT)
def lattice(c):
    for mu, lam in EDGES:
        (x0, y0), (x1, y1) = POS[mu], POS[lam]
        c.segment((x0, y0 + height(mu) / 2 + 0.05), (x1, y1 - height(lam) / 2 - 0.05), color="muted", width=0.5)
    for lam, (x, y) in POS.items():
        left, top = x - width(lam) / 2, y + height(lam) / 2
        if not lam:
            c.label((x, y), r"\emptyset", pos="center", size="footnotesize")
        for i, r in enumerate(lam):
            for j in range(r):
                a, b = left + j * B, top - i * B
                c.polygon([(a, b), (a + B, b), (a + B, b - B), (a, b - B)], fill=tint("accent", 0.8), color="ink",
                          width=0.5)
        c.label((x + width(lam) / 2 + 0.05, top), str(F[lam]), pos="right", size="scriptsize", color="accent")
