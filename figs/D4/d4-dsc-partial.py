"""D4, Chapter 10, fig:dsc-partial. Two colorings in one box and their half difference.

The system is the one of fig:dsc-boxes: the points 1, ..., 10, S_1 = {1, ..., 6}, S_2 = {4, ..., 10} and Delta = 5/2.
The program goes through c = 0, ..., 1023 (bit j = 1 for point j + 1 colored +1), finds the box with the most
colorings, takes its first coloring chi_1, and takes as chi_2 the first coloring of the box at Hamming distance 6
from chi_1. (The farthest coloring of this box is -chi_1, at distance 10, which PartialSearch in
examples/D4/discrepancy would take; it gives a full coloring y.) Then y = (chi_1 - chi_2)/2 is a partial coloring.
The program checks that the box is (0, 0), that y has 6 nonzero entries, that -chi_1 lies in the box, that y has
entries in {-1, 0, 1}, and that |y(S_i)| < Delta for both sets. Each row is drawn as ten cells with the signs, and
the set sums stand at the right.
"""

from math import floor

from mhb.figlib import FULL, figure

N, DELTA = 10, 2.5
SETS = [range(0, 6), range(3, 10)]


def col(c):
    return [1 if c >> j & 1 else -1 for j in range(N)]


def key(x):
    return tuple(floor(sum(x[j] for j in s) / (2 * DELTA) + 0.5) for s in SETS)


BOXES = {}
BIG = None
for c in range(1 << N):
    k = key(col(c))
    BOXES.setdefault(k, []).append(c)
    if BIG is None or len(BOXES[k]) > len(BOXES[BIG]):
        BIG = k
C1 = BOXES[BIG][0]
C2 = next(c for c in BOXES[BIG] if bin(c ^ C1).count("1") == 6)
X1, X2 = col(C1), col(C2)
Y = [(a - b) // 2 for a, b in zip(X1, X2)]
ROWS = [(r"\chi_1", X1), (r"\chi_2", X2), ("y", Y)]


def sums(x):
    return [sum(x[j] for j in s) for s in SETS]


assert BIG == (0, 0)
assert sum(1 for v in Y if v) == 6 and (C1 ^ ((1 << N) - 1)) in BOXES[BIG]
assert set(Y) <= {-1, 0, 1} and all(abs(v) < DELTA for v in sums(Y))

ALT = ("Three rows of ten cells, labeled chi_1, chi_2 and y, with a plus, minus or zero sign in each cell. "
       "Brackets below mark the first six points as S_1 and the last seven as S_2. The first two rows are colorings "
       "whose two set sums lie in the same box. The third row is half their difference: it is zero where they "
       "agree, at four points, and plus or minus elsewhere; both of its set sums are 0.")


@figure("d4-dsc-partial", size=(FULL, 1.9), alt=ALT)
def partial(c):
    for r, (name, x) in enumerate(ROWS):
        y0 = -1.3 * r
        c.label((-0.4, y0 + 0.5), name, pos="left", size="footnotesize")
        for j, v in enumerate(x):
            pts = [(j, y0), (j + 1, y0), (j + 1, y0 + 1), (j, y0 + 1)]
            if v == 0:
                c.polygon(pts, color="light", width=0.4)
            else:
                c.region(pts, color="accent", k=0.55 if v > 0 else 0.85, edge="muted", width=0.4)
            c.label((j + 0.5, y0 + 0.5), {1: "+", -1: "-", 0: "0"}[v], pos="center", size="footnotesize")
        s1, s2 = sums(x)
        c.label((N + 0.5, y0 + 0.5), rf"{name}(S_1) = {s1}, \ {name}(S_2) = {s2}", pos="right",
                size="footnotesize")
    c.brace((6, -2.7), (0, -2.7), r"S_1", size="footnotesize")
    c.brace((10, -3.5), (3, -3.5), r"S_2", size="footnotesize")
