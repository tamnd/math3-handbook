"""A8, Chapter 9, fig:ytab-branching. The branching rule on Young's lattice from level 0 to level 5.

The program lists the partitions of n = 0, ..., 5 and joins mu to lambda when lambda is mu plus one box. It checks the
branching rule on these levels: the degrees f^lambda, computed by brute force as numbers of standard tableaux, equal
the sums of f^mu over the mu joined to lambda one level below. It checks that the diagrams below (3, 2) are (3, 1) and
(2, 2), with 3 + 2 = 5 = f^(3, 2).
"""

import itertools

from mhb.figlib import FULL, figure, tint

M = 5


def partitions(n, m=None):
    m = n if m is None else m
    if n == 0:
        return [()]
    return [(k,) + r for k in range(min(n, m), 0, -1) for r in partitions(n - k, k)]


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
F = {lam: standard(lam) for row in LEVELS for lam in row}
assert all(F[lam] == sum(F[mu] for mu in below(lam)) for row in LEVELS[1:] for lam in row)
TOP = (3, 2)
assert sorted(below(TOP)) == [(2, 2), (3, 1)] and F[(3, 1)] + F[(2, 2)] == F[TOP] == 5
EDGES = [(mu, lam) for row in LEVELS[1:] for lam in row for mu in below(lam)]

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


ALT = ("Young's lattice: six levels of small Young diagrams, from the empty diagram at the bottom to the seven "
       "partitions of 5 at the top, with edges between diagrams that differ by one box. The diagram 3 2 at the top "
       "and the diagrams 3 1 and 2 2 below it are darker, and the two edges between them are thick.")


@figure("a8-ytab-branching", size=(FULL, 3.4), alt=ALT)
def branching(c):
    for mu, lam in EDGES:
        (x0, y0), (x1, y1) = POS[mu], POS[lam]
        hot = lam == TOP
        c.segment((x0, y0 + height(mu) / 2 + 0.05), (x1, y1 - height(lam) / 2 - 0.05),
                  color="accent" if hot else "muted", width=1.4 if hot else 0.5)
    for lam, (x, y) in POS.items():
        left, top = x - width(lam) / 2, y + height(lam) / 2
        if not lam:
            c.label((x, y), r"\emptyset", pos="center", size="footnotesize")
        k = 0.45 if lam == TOP or lam in below(TOP) else 0.85
        for i, r in enumerate(lam):
            for j in range(r):
                a, b = left + j * B, top - i * B
                c.polygon([(a, b), (a + B, b), (a + B, b - B), (a, b - B)], fill=tint("accent", k), color="ink",
                          width=0.5)
