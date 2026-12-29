"""F10, Chapter 5, fig:etop-beck-chevalley. The Beck-Chevalley condition in sets.

f maps X' = {0, 1, 2, 3} onto X = {0, 1, 2} by f = (0, 1, 1, 2). The subset A = {1, 2} of X has the inverse image
A' = {1, 2, 3}, and f' is the restriction of f to A'. For each subset U of A the program computes the two ways
around the square, the inverse image under f of U as a subset of X and the inverse image under f' of U as a subset
of A', and checks that they are the same subset of X'.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, tint

XP, X = [0, 1, 2, 3], [0, 1, 2]
F = {0: 0, 1: 1, 2: 1, 3: 2}
A = {1, 2}
AP = {x for x in XP if F[x] in A}
assert set(F.values()) == set(X) and AP == {1, 2, 3}
SUBSETS = [set(s) for k in range(len(A) + 1) for s in combinations(sorted(A), k)]
for U in SUBSETS:
    way1 = {x for x in XP if F[x] in U}                 # f^{-1}(exists_m U)
    way2 = {x for x in AP if F[x] in U}                 # exists_{m'} f'^{-1}(U)
    assert way1 == way2
assert len(SUBSETS) == 4

ALT = ("Four dots in a top row for X prime and three dots in a bottom row for X. Arrows go down from each top dot to "
       "its image: the first to the first, the second and third to the second, the fourth to the third. A shaded "
       "box marks A, the last two bottom dots, and a shaded box marks A prime, the last three top dots.")


@figure("f10-etop-beck-chevalley", size=(FULL * 0.6, 1.6), alt=ALT)
def bc(c):
    c.view(-1.0, 4.0, -0.6, 2.0)
    top = {x: (x, 1.4) for x in XP}
    bot = {x: (0.5 + 1.0 * x, 0.0) for x in X}
    c.rounded_rect(0.7, 1.15, 3.3, 1.65, 0.15, color="accent", width=0.6, fill=tint("accent", 0.85))
    c.rounded_rect(1.2, -0.25, 2.8, 0.25, 0.15, color="accent", width=0.6, fill=tint("accent", 0.85))
    for x in XP:
        c.point(top[x])
        q = bot[F[x]]
        c.arrow((top[x][0], 1.28), (q[0] + 0.12 * (top[x][0] - q[0]), 0.13), color="muted", width=0.6)
    for x in X:
        c.point(bot[x])
    c.label((-0.5, 1.4), "X'", pos="center")
    c.label((-0.5, 0.0), "X", pos="center")
    c.label((3.6, 1.4), "A'", pos="center", color="accent")
    c.label((3.15, 0.0), "A", pos="center", color="accent")
    c.label((-0.35, 0.7), "f", pos="center")
