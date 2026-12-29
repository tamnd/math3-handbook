"""F10, Chapter 3, fig:shfs-plus. Two covers of U = (0, 4), a common refinement, and two families that agree on it.

The presheaf is the presheaf of continuous functions. The family on the cover S = {(0, 2.5), (1.5, 4)} and the family
on the cover R = {(0, 1.2), (1, 3), (2.8, 4)} are given by different formulas. The four intervals of T each lie in a
member of S and in a member of R, and they cover U. The program checks the covers, the inclusions, that each family
matches, and that the two families agree on each member of T, so (S, x) ~ (R, y) in the plus construction.
"""

import numpy as np

from mhb.figlib import FULL, figure

from _gtop import bar, covers, meet

U = (0.0, 4.0)
S = [(0.0, 2.5), (1.5, 4.0)]
R = [(0.0, 1.2), (1.0, 3.0), (2.8, 4.0)]
T = [(0.0, 1.2), (1.0, 2.5), (1.5, 3.0), (2.8, 4.0)]
for fam in (S, R, T):
    assert covers(fam, U)


def inside(i, j):
    return j[0] <= i[0] and i[1] <= j[1]


for t in T:
    assert any(inside(t, s) for s in S) and any(inside(t, r) for r in R)


# The members of the two families: the same function, written about different centres.
X = [lambda x: np.sin(x) + 0.1 * x,
     lambda x: np.sin(2) * np.cos(x - 2) + np.cos(2) * np.sin(x - 2) + 0.2 + 0.1 * (x - 2)]
Y = [lambda x: 2 * np.sin(x / 2) * np.cos(x / 2) + 0.1 * x,
     lambda x: np.sin(x) + 0.05 * (2 * x),
     lambda x: -np.sin(x - np.pi) + 0.1 * x]


def agree(i, f, j, h):
    o = meet(i, j)
    if o is None:
        return True
    xs = np.linspace(o[0], o[1], 201)[1:-1]
    return float(np.max(np.abs(f(xs) - h(xs)))) < 1e-12


for fam, xs in ((S, X), (R, Y)):
    for i in range(len(fam)):
        for j in range(len(fam)):
            assert agree(fam[i], xs[i], fam[j], xs[j])      # each family matches
for t in T:
    s = next(k for k in range(2) if inside(t, S[k]))
    r = next(k for k in range(3) if inside(t, R[k]))
    assert agree(t, X[s], t, Y[r])                          # the families agree on t

ALT = ("Three rows of open intervals over a common axis from 0 to 4. Row S has two overlapping intervals, from 0 to "
       "2.5 and from 1.5 to 4. Row R has three, from 0 to 1.2, from 1 to 3 and from 2.8 to 4. Row T has four, from 0 "
       "to 1.2, from 1 to 2.5, from 1.5 to 3 and from 2.8 to 4. Each interval of T lies under an interval of S and an "
       "interval of R.")

ROWS = (("S", S, "series1", 2.0), ("R", R, "series2", 1.0), ("T", T, "series3", 0.0))
STEP = 0.28


@figure("f10-shfs-plus", size=(FULL, 1.75), aspect="auto", alt=ALT)
def plus(c):
    c.view(-0.75, 4.25, -0.75, 2.55)
    for name, fam, col, y in ROWS:
        c.text((-0.25, y + STEP / 2), name, pos="left", color=col, size="footnotesize")
        for k, (a, b) in enumerate(fam):
            bar(c, a, b, y + STEP * (k % 2), "", color=col)
    c.segment((0.0, -0.45), (4.0, -0.45), color="muted")
    for x in range(5):
        c.tick((x, -0.45), (0, 1))
        c.label((x, -0.45), str(x), pos="below", size="footnotesize", gap=2.6)
    for a, b in T:
        for x in (a, b):
            if 0 < x < 4:
                c.segment((x, -0.12), (x, 2.0 + STEP + 0.12), color="light", dash="dotted")
