"""A3, Chapter 11, fig:pres-coset-table. The finished coset table of A_4 = <a, b | a^2, b^3, (ab)^3> over <a>.

The table is the one that the package toddcoxeter returns (rows numbered from 1). The program checks that every
relator closes at every row, that a closes at row 1, that each column is a permutation, and that the two permutations
a = (2 4)(3 5) and b = (1 2 3)(4 5 6) of the rows generate a group of order 12 in which row 1 has a stabilizer of
order 2. So the six rows are the six cosets of <a>, and the group has order 12.
"""

import math

from mhb.figlib import FULL, figure

# row: (row * a, row * b, row * b^-1)
T = {1: (1, 2, 3), 2: (4, 3, 1), 3: (5, 1, 2), 4: (2, 5, 6), 5: (3, 6, 4), 6: (6, 4, 5)}
COL = {"a": 0, "b": 1, "B": 2}
for i in T:
    for w in ("aa", "bbb", "ababab", "bB"):
        j = i
        for x in w:
            j = T[j][COL[x]]
        assert j == i
assert T[1][0] == 1
for k in range(3):
    assert sorted(T[i][k] for i in T) == list(range(1, 7))

A = tuple(T[i][0] - 1 for i in range(1, 7))
B = tuple(T[i][1] - 1 for i in range(1, 7))
group = {tuple(range(6))}
todo = list(group)
while todo:
    x = todo.pop()
    for g in (A, B):
        y = tuple(g[x[i]] for i in range(6))
        if y not in group:
            group.add(y)
            todo.append(y)
assert len(group) == 12
assert sum(1 for g in group if g[0] == 0) == 2

ALT = ("Left: a table with rows 1 to 6 and columns a, b and b inverse. Row 1 reads 1, 2, 3; row 2 reads 4, 3, 1; row "
       "3 reads 5, 1, 2; row 4 reads 2, 5, 6; row 5 reads 3, 6, 4; row 6 reads 6, 4, 5. Right: the same table as a "
       "graph. The b arrows form two triangles, 1 to 2 to 3 inside and 4 to 5 to 6 outside. The a edges join 2 to 4 "
       "and 3 to 5, with loops at 1 and 6.")


def table(c):
    w, h = 0.7, 0.42
    heads = ["a", "b", "b^{-1}"]
    for k, t in enumerate(heads):
        c.label(((k + 1) * w, 0), t, pos="center", size="footnotesize")
    for i in range(1, 7):
        y = -i * h
        c.label((0, y), str(i), pos="center", size="footnotesize", color="muted")
        for k in range(3):
            c.label(((k + 1) * w, y), str(T[i][k]), pos="center", size="footnotesize")
    c.segment((-0.3, -h / 2), (3.5 * w, -h / 2), color="ink", width=0.5)
    c.segment((w / 2, 0.25), (w / 2, -6.5 * h), color="ink", width=0.5)


def at(i):
    inner = {1: 90, 2: 210, 3: 330}
    outer = {6: 90, 4: 210, 5: 330}
    if i in inner:
        t, r = inner[i], 0.62
    else:
        t, r = outer[i], 1.55
    t = math.radians(t)
    return (r * math.cos(t), r * math.sin(t))


def shrink(p, q, d=0.16):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    return [(p[0] + d * dx / L, p[1] + d * dy / L), (q[0] - d * dx / L, q[1] - d * dy / L)]


def graph(c):
    for i in T:
        j = T[i][1]
        c.path(shrink(at(i), at(j)), color="series2", width=0.8, arrow="->")
    for i, j in ((2, 4), (3, 5)):
        c.path(shrink(at(i), at(j)), color="series1", width=0.8)
    x, y = at(1)
    c.circle((x, y - 0.15), 0.15, color="series1", width=0.8)
    x, y = at(6)
    c.circle((x, y + 0.15), 0.15, color="series1", width=0.8)
    pos = {1: "above", 6: "below", 2: "above left", 3: "above right", 4: "left", 5: "right"}
    for i in T:
        c.point(at(i), r=1.8)
        c.label(at(i), str(i), pos=pos[i], size="footnotesize", gap=3)


@figure("a3-pres-coset-table", size=(FULL, 2.9), panels=2, alt=ALT)
def coset(*cs):
    table(cs[0])
    graph(cs[1])
