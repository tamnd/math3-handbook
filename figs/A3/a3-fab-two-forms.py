"""A3, Chapter 8, fig:fab-two-forms. The six abelian groups of order 72 = 2^3 3^2, in both forms.

For each pair of partitions, of 3 for the prime 2 and of 2 for the prime 3, the powers of 2 fill the top row and the
powers of 3 the middle row, both pushed to the right and sorted so that they grow to the right. The product of each
column is an invariant factor, written in the bottom row; each divides the next. The program computes the invariant
factors from the elementary divisors and checks that the six lists differ and that each multiplies to 72.
"""

from math import prod

from mhb.figlib import FULL, figure

P2 = [[3], [1, 2], [1, 1, 1]]
P3 = [[2], [1, 1]]
GROUPS = []
for a in P2:
    for b in P3:
        width = max(len(a), len(b))
        top = [1] * (width - len(a)) + [2 ** e for e in a]
        mid = [1] * (width - len(b)) + [3 ** e for e in b]
        inv = [x * y for x, y in zip(top, mid)]
        assert prod(inv) == 72
        assert all(inv[i + 1] % inv[i] == 0 for i in range(width - 1))
        GROUPS.append((top, mid, inv))
assert len({tuple(g[2]) for g in GROUPS}) == 6
assert sorted(tuple(g[2]) for g in GROUPS) == sorted([(72,), (3, 24), (2, 36), (6, 12), (2, 2, 18), (2, 6, 6)])

ALT = ("Six small tables, one for each abelian group of order 72. Each has a row of powers of 2, a row of powers of 3 and, "
       "under a line, their column products. For example the powers 2 and 4 over 3 and 3 give the invariant factors 6 "
       "and 12, and the powers 2, 2, 2 over 1, 3, 3 give 2, 6, 6.")


@figure("a3-fab-two-forms", size=(FULL, 2.2), panels=6, cols=3, alt=ALT)
def two_forms(*cs):
    for c, (top, mid, inv) in zip(cs, GROUPS):
        w = 3
        off = w - len(top)
        for k, row in enumerate((top, mid)):
            for j, x in enumerate(row):
                if x > 1:
                    c.label((off + j, -0.6 * k), str(x), pos="center", size="footnotesize",
                            color="series1" if k == 0 else "series2")
        c.segment((off - 0.4, -0.95), (w - 0.6, -0.95), color="muted", width=0.5)
        for j, x in enumerate(inv):
            c.label((off + j, -1.35), str(x), pos="center", size="footnotesize")
        c.label((-0.7, 0), "2", pos="center", size="scriptsize", color="muted")
        c.label((-0.7, -0.6), "3", pos="center", size="scriptsize", color="muted")
        c.label((-0.7, -1.35), r"d_i", pos="center", size="scriptsize", color="muted")
        c.point((w - 0.2, 0.2), r=0.01, color="light")
