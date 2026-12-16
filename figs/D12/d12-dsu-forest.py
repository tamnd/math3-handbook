"""D12, Chapter 5, fig:dsu-forest. A forest before and after two unions by rank.

The program builds the forest on the elements 0 to 7 from singletons by union by rank: Union(1, 2), Union(0, 3),
Union(0, 1) and Union(4, 5). That is the left panel: a tree of rank 2 with root 0, a tree of rank 1 with root 4, and
the singletons 6 and 7. Then it does Union(0, 4) and Union(6, 7), the right panel. It checks the ranks of the text: the
first link puts the root of rank 1 below the root of rank 2 and changes no rank, and the second link makes 6 a root of
rank 1. It also checks that each tree of rank r has at least 2^r nodes.
"""

from mhb.figlib import FULL, figure, style, tint

parent = list(range(8))
rank = [0] * 8


def find(x):
    while parent[x] != x:
        x = parent[x]
    return x


def union(x, y):
    r, q = find(x), find(y)
    if r == q:
        return
    if rank[r] < rank[q]:
        r, q = q, r
    parent[q] = r
    if rank[r] == rank[q]:
        rank[r] += 1


for a, b in ((1, 2), (0, 3), (0, 1), (4, 5)):
    union(a, b)
BEFORE = (parent[:], rank[:])
assert BEFORE == ([0, 0, 1, 0, 4, 4, 6, 7], [2, 1, 0, 0, 1, 0, 0, 0])
union(0, 4)
union(6, 7)
AFTER = (parent[:], rank[:])
assert AFTER == ([0, 0, 1, 0, 0, 4, 6, 6], [2, 1, 0, 0, 1, 0, 1, 0])


def root(p, y):
    while p[y] != y:
        y = p[y]
    return y


for p, rk in (BEFORE, AFTER):
    for x in range(8):
        if p[x] == x:
            assert sum(1 for y in range(8) if root(p, y) == x) >= 2 ** rk[x]

R, DY = 0.2, 0.62
POS_BEFORE = {0: (0.9, 0), 1: (0.5, -1), 3: (1.3, -1), 2: (0.5, -2), 4: (2.3, 0), 5: (2.3, -1), 6: (3.1, 0),
              7: (3.7, 0)}
POS_AFTER = {0: (1.0, 0), 1: (0.4, -1), 3: (1.0, -1), 4: (1.6, -1), 2: (0.4, -2), 5: (1.6, -2), 6: (2.6, 0),
             7: (2.6, -1)}

ALT = ("Two panels of trees with the rank in each circle. On the left: a tree whose root has rank 2, with a child "
       "of rank 1 (which has a child of rank 0) and a child of rank 0; a tree whose root has rank 1 with one child "
       "of rank 0; and two single nodes of rank 0. On the right: the root of rank 1 is now a third child of the "
       "root of rank 2, which keeps rank 2; and one single node hangs below the other, whose rank is now 1.")


def draw(c, state, pos, new):
    p, rk = state
    for x, q in enumerate(p):
        if q != x:
            (x0, y0), (x1, y1) = pos[x], pos[q]
            c.segment((x0, y0 * DY), (x1, y1 * DY), color="accent" if x in new else "muted",
                      width=style.VECTOR if x in new else style.CTRL)
    for x in range(8):
        xx, yy = pos[x]
        c.circle((xx, yy * DY), R, color="ink", width=style.CTRL,
                 fill=tint("accent", 0.6) if p[x] == x else "white")
        c.label((xx, yy * DY), str(rk[x]), pos="center", size="footnotesize")


@figure("d12-dsu-forest", size=(FULL, 1.75), panels=2, alt=ALT)
def forest(before, after):
    draw(before, BEFORE, POS_BEFORE, ())
    before.text((2.1, 0.55), "before", size="footnotesize")
    draw(after, AFTER, POS_AFTER, (4, 7))
    after.text((1.5, 0.55), "after two unions", size="footnotesize")
