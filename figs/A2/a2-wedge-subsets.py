"""A2, Chapter 12, fig:wedge-subsets. The basis of the exterior algebra of F^3 is indexed by the subsets of {1, 2, 3}.

(a) The eight subsets ordered by inclusion, in rows by size: the row k holds the basis e_S of the k-th exterior power,
and the sizes of the rows are 1, 3, 3, 1. (b) The dimensions C(n, k) of the exterior powers of F^n for n = 0, ..., 6,
as Pascal's triangle; row n sums to 2^n. The program builds the subsets with itertools and checks the counts.
"""

import itertools
import math

from mhb.figlib import FULL, figure, style

N = 3
ROWS = [list(itertools.combinations(range(1, N + 1), k)) for k in range(N + 1)]
assert [len(r) for r in ROWS] == [1, 3, 3, 1]
PASCAL = [[math.comb(n, k) for k in range(n + 1)] for n in range(7)]
assert all(sum(r) == 2 ** n for n, r in enumerate(PASCAL))


def name(s):
    if not s:
        return "1"
    return r" \wedge ".join(f"e_{i}" for i in s)


POS = {}
for k, row in enumerate(ROWS):
    for j, s in enumerate(row):
        POS[s] = (1.55 * (j - (len(row) - 1) / 2), 1.0 * k)

ALT = ("Left: a diagram of the eight basis elements in four rows. The bottom row is 1; above it e1, e2, e3; above "
       "those e1 wedge e2, e1 wedge e3, e2 wedge e3; at the top e1 wedge e2 wedge e3. Lines join each element to those "
       "of the next row that contain one more vector. Right: Pascal's triangle with the rows 1; 1 1; 1 2 1; up to "
       "1 6 15 20 15 6 1, and the row sums 1, 2, 4, ..., 64 at the right.")


@figure("a2-wedge-subsets", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def subsets(a, b):
    for k in range(N):
        for s in ROWS[k]:
            for t in ROWS[k + 1]:
                if set(s) <= set(t):
                    a.segment(POS[s], POS[t], color="light", width=style.CONSTR)
    for k, row in enumerate(ROWS):
        for s in row:
            a.label(POS[s], name(s), pos="center", size="footnotesize", halo=True)
        a.label((-2.75, k), f"{len(row)}", pos="center", size="footnotesize", color="accent")
    a.caption = r"basis of $\Lambda(F^3)$"
    for n, row in enumerate(PASCAL):
        for k, x in enumerate(row):
            b.label((0.62 * (k - n / 2), -0.42 * n), str(x), pos="center", size="scriptsize",
                    color="accent" if n == N else "ink")
        b.label((2.6, -0.42 * n), str(2 ** n), pos="center", size="scriptsize", color="muted")
    b.caption = r"$\dim \Lambda^k(F^n) = \binom{n}{k}$, sums $2^n$"
