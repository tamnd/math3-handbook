"""D2, Chapter 3, fig:pst-opening. The 24 permutations of [4] in rows by their number of inversions.

Row k holds the permutations with k inversions; the row sizes 1, 3, 5, 6, 5, 3, 1 are the coefficients of
(1)(1 + q)(1 + q + q^2)(1 + q + q^2 + q^3). Two permutations are joined when one comes from the other by the exchange
of the neighbours in places i and i + 1 that are in increasing order; the edge then goes down one row, and its colour
and dash give i. The method: the program lists the permutations, counts the inversions, checks the row sizes against
the product, and checks that each exchange of increasing neighbours adds exactly one inversion. The order inside a
row puts each permutation near the mean place of its neighbours in the row above.
"""

from itertools import permutations

from mhb.figlib import FULL, figure, style

N = 4


def inv(w):
    return sum(w[i] > w[j] for i in range(len(w)) for j in range(i + 1, len(w)))


PERMS = list(permutations(range(1, N + 1)))
ROWS = [[w for w in PERMS if inv(w) == k] for k in range(N * (N - 1) // 2 + 1)]
prod = [1]
for k in range(1, N + 1):
    new = [0] * (len(prod) + k - 1)
    for i, a in enumerate(prod):
        for j in range(k):
            new[i + j] += a
    prod = new
assert [len(r) for r in ROWS] == prod == [1, 3, 5, 6, 5, 3, 1]

EDGES = []
for w in PERMS:
    for i in range(N - 1):
        if w[i] < w[i + 1]:
            v = list(w)
            v[i], v[i + 1] = v[i + 1], v[i]
            assert inv(v) == inv(w) + 1
            EDGES.append((w, tuple(v), i))
assert len(EDGES) == 36

DX, DY = 1.05, 0.62
POS = {}
for k, row in enumerate(ROWS):
    if k > 0:
        def mean(w):
            xs = [POS[a][0] for a, b, _ in EDGES if b == w]
            return sum(xs) / len(xs)
        row.sort(key=lambda w: (mean(w), w))
    for j, w in enumerate(row):
        POS[w] = ((j - (len(row) - 1) / 2) * DX, -k * DY)

ALT = ("Twenty-four four-digit permutations in seven rows of 1, 3, 5, 6, 5, 3 and 1, from 1234 at the top to 4321 "
       "at the bottom. Lines in three colours and dash styles join each permutation to those one row lower that come "
       "from it by an exchange of two neighbours. On the left each row has its number of inversions.")


@figure("d2-pst-opening", size=(FULL, 3.2), alt=ALT)
def opening(c):
    for a, b, i in EDGES:
        c.segment(POS[a], POS[b], color=f"series{i + 1}", width=style.CTRL, dash=style.SERIES_DASH[i])
    for w, p in POS.items():
        c.text(p, "".join(map(str, w)), size="footnotesize", halo=True)
    for k in range(len(ROWS)):
        c.label((-3.6, -k * DY), rf"\operatorname{{inv}} = {k}", pos="center", size="footnotesize", color="muted")
