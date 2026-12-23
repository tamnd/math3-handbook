"""A1, Chapter 6, fig:rank-nullity. Rank and nullity of the powers D^k of the derivative on P_3, k = 0, ..., 4.

The method: the program forms the matrix of D in the basis 1, x, x^2, x^3, takes its powers, and computes the rank of
each power by exact elimination (figlib.geom.rank); the nullity is 4 minus the rank. Each bar is split into the rank,
tinted in the accent, and the nullity, in grey, and the program checks rank + nullity = 4 and the kernel P_{k-1}.
"""

from mhb.figlib import figure, style
from mhb.figlib.geom import rank

D = [[0, 1, 0, 0], [0, 0, 2, 0], [0, 0, 0, 3], [0, 0, 0, 0]]


def power(M, k):
    out = [[int(i == j) for j in range(4)] for i in range(4)]
    for _ in range(k):
        out = [[sum(out[i][m] * M[m][j] for m in range(4)) for j in range(4)] for i in range(4)]
    return out


RANKS = [rank(power(D, k)) for k in range(5)]
assert RANKS == [4, 3, 2, 1, 0]
NULL = [4 - r for r in RANKS]
assert NULL == [min(k, 4) for k in range(5)]
H = 0.62


ALT = ("Five bars of length 4 on a scale from 0 to 4, for D to the 0 up to D to the 4, each split into a tinted "
       "rank part and a grey nullity part: 4 and 0, labelled rank 4; 3 and 1; 2 and 2; 1 and 3; 0 and 4, labelled "
       "nullity 4.")


@figure("a1-rank-nullity", size=(3.9, 1.9), aspect="auto", alt=ALT)
def rank_nullity(c):
    for k, (r, n) in enumerate(zip(RANKS, NULL, strict=True)):
        y = -k
        if r:
            c.region([(0, y), (r, y), (r, y - H), (0, y - H)], color="accent", k=0.6, edge="ink", width=style.CTRL)
            c.text((r / 2, y - H / 2), f"rank {r}" if k == 0 else str(r), size="footnotesize")
        if n:
            c.region([(r, y), (4, y), (4, y - H), (r, y - H)], color="muted", k=0.8, edge="ink", width=style.CTRL)
            c.text(((r + 4) / 2, y - H / 2), f"nullity {n}" if k == 4 else str(n), size="footnotesize")
        c.label((0, y - H / 2), rf"D^{k}", pos="left")
    for x in range(5):
        c.tick((x, -4 - H), (0, 1))
        c.label((x, -4 - H), str(x), pos="below", size="footnotesize")
    c.segment((0, -4 - H), (4, -4 - H), color="ink", width=style.AXIS)
