"""D15, Chapter 5, fig:rwg-wilson. Three walks of Wilson's algorithm on the 3 x 3 grid with the root 4.

The walks are those of ex:rwg-wilson-grid, made with rand.NewPCG(2026, 33) in Go (the test TestExerciseExtra of
examples/D15/walks checks them). The program checks that each step joins grid neighbours, that the walks make 10 steps
in total, that each walk stops at its first vertex of the tree, and that the loop-erasures give the tree with the
edges 01, 14, 25, 58, 78, 47, 36, 67, a spanning tree of the grid.
"""

from mhb.figlib import figure, style

WALKS = [[0, 3, 0, 1, 4], [2, 5, 8, 7, 4], [3, 6, 7]]
ROOT = 4


def adjacent(a, b):
    return abs(a // 3 - b // 3) + abs(a % 3 - b % 3) == 1


def erase(walk):
    path = []
    for x in walk:
        path = path[:path.index(x) + 1] if x in path else path + [x]
    return path


assert all(adjacent(a, b) for w in WALKS for a, b in zip(w, w[1:]))
assert sum(len(w) - 1 for w in WALKS) == 10
TREES, intree, edges = [], {ROOT}, []
for w in WALKS:
    assert w[0] not in intree and w[-1] in intree and not any(x in intree for x in w[:-1])
    br = erase(w)
    edges += [frozenset(e) for e in zip(br, br[1:])]
    intree |= set(br)
    TREES.append(list(edges))
assert set(edges) == {frozenset((int(s[0]), int(s[1]))) for s in "01 14 25 58 78 47 36 67".split()}
assert len(edges) == 8 and intree == set(range(9))

ALT = ("Three copies of the 3 by 3 grid side by side, with the vertices 0, 1, 2 in the top row, 3, 4, 5 in the middle "
       "row and 6, 7, 8 in the bottom row; the root 4 in the centre is circled. Left: grey arrows show the walk 0, 3, "
       "0, 1, 4, and black edges show the branch 0, 1, 4. Middle: grey arrows show the walk 2, 5, 8, 7, 4, and the "
       "black tree now also has the branch 2, 5, 8, 7, 4. Right: grey arrows show the walk 3, 6, 7, and the black "
       "tree, now with the branch 3, 6, 7, reaches all nine vertices.")

S = 0.62
GAP = 2.35


def pos(v, k):
    return (k * GAP + S * (v % 3), -S * (v // 3))


@figure("d15-rwg-wilson", size=(0.95 * 5.3, 1.75), aspect="equal", alt=ALT)
def draw(c):
    for k in range(3):
        for a in range(9):
            for b in range(a + 1, 9):
                if adjacent(a, b):
                    c.segment(pos(a, k), pos(b, k), color="light", width=style.CONSTR)
        for e in TREES[k]:
            a, b = sorted(e)
            c.segment(pos(a, k), pos(b, k), width=2.0)
        for a, b in zip(WALKS[k], WALKS[k][1:]):
            (x0, y0), (x1, y1) = pos(a, k), pos(b, k)
            dx, dy = (x1 - x0) / S, (y1 - y0) / S
            ox, oy = -dy * 0.08, dx * 0.08
            c.arrow((x0 + 0.16 * dx + ox, y0 + 0.16 * dy + oy), (x1 - 0.16 * dx + ox, y1 - 0.16 * dy + oy),
                    color="muted", width=style.VECTOR)
        for v in range(9):
            c.point(pos(v, k), r=2.0)
            c.label(pos(v, k), str(v), pos="above left", size="scriptsize", gap=5.0 if v == ROOT else 2.0)
        c.circle(pos(ROOT, k), 0.1, color="series2", width=style.VECTOR)
