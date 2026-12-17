"""C3, Chapter 8, fig:spm-nd-grid. The separators of nested dissection on the 15 by 15 grid at the first three
levels.

The program runs the nested dissection rule of examples/C3/sparse on k = 15 = 2^4 - 1 and checks the separators of
the first three levels: one middle column of 15 points, two half rows of 7 points, and four columns of 7 points
in the four squares of side 7. Removing the 15 + 14 + 28 = 57 points of these separators leaves 8 rectangles of 7 rows and 3
columns with no edge between two of them."""

from _spm import grid_graph, nested_dissection
from mhb.figlib import WIDE, figure

K = 15
G = grid_graph(K)
ORDER, SEPS = nested_dissection(K)
LEVEL = {d: [s for (dd, s, _) in SEPS if dd == d] for d in range(3)}
assert [len(LEVEL[d]) for d in range(3)] == [1, 2, 4]
assert [len(s) for s in LEVEL[0]] == [15] and all(len(s) == 7 for d in (1, 2) for s in LEVEL[d])
REMOVED = {v for d in range(3) for s in LEVEL[d] for v in s}
assert len(REMOVED) == 57
REST = set(range(K * K)) - REMOVED
seen, parts = set(), []
for v in sorted(REST):
    if v in seen:
        continue
    comp, stack = {v}, [v]
    while stack:
        u = stack.pop()
        for w in G[u]:
            if w in REST and w not in comp:
                comp.add(w)
                stack.append(w)
    seen |= comp
    parts.append(comp)
assert len(parts) == 8 and all(len(p) == 21 for p in parts)

ALT = ("A 15 by 15 grid of points with light grid lines. The middle column is a thick line in the first colour, "
       "the middle rows of the left and right halves are thick lines in the second colour, and the middle columns "
       "of the four quarter squares are thick lines in the third colour. The other points are small grey dots, "
       "in eight blocks of 7 rows and 3 columns.")


def xy(v):
    i, j = divmod(v, K)
    return (j, K - 1 - i)


@figure("c3-spm-nd-grid", size=(WIDE * 0.6, 2.6), alt=ALT)
def nd_grid(c):
    for t in range(K):
        c.segment((0, t), (K - 1, t), color="light", width=0.4)
        c.segment((t, 0), (t, K - 1), color="light", width=0.4)
    for v in REST:
        c.point(xy(v), r=1.0, color="muted")
    for d, col in zip(range(3), ("series1", "series2", "series3")):
        for s in LEVEL[d]:
            c.segment(xy(s[0]), xy(s[-1]), color=col, width=2.2)
            for v in s:
                c.point(xy(v), r=1.8, color=col)
    c.label((7, K - 0.6), "1", pos="above", size="scriptsize", color="series1")
    c.label((-0.4, 7), "2", pos="left", size="scriptsize", color="series2")
    c.label((3, K - 0.6), "3", pos="above", size="scriptsize", color="series3")
