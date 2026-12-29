"""D13, Chapter 1, fig:dlw-maximum. The nine maximum antichains of two disjoint chains a1 < a2 < a3 and
b1 < b2 < b3, in the order of @sec:dlw-maximum. Checked: the width is 2, there are nine maximum antichains, and the
cover relations of the order on them are the edges of the 3 by 3 grid drawn."""

from itertools import combinations

from mhb.figlib import figure

E = [("a", i) for i in (1, 2, 3)] + [("b", i) for i in (1, 2, 3)]
LE = {(x, y) for x in E for y in E if x[0] == y[0] and x[1] <= y[1]}


def anti(s):
    return all((x, y) not in LE and (y, x) not in LE for x, y in combinations(s, 2))


assert not any(anti(s) for s in combinations(E, 3))
MAXIMUM = [frozenset(s) for s in combinations(E, 2) if anti(s)]
assert len(MAXIMUM) == 9


def prec(p, q):
    return all(any((x, y) in LE for y in q) for x in p)


LT = {(p, q) for p in MAXIMUM for q in MAXIMUM if p != q and prec(p, q)}
COVERS = {(p, q) for p, q in LT if not any((p, r) in LT and (r, q) in LT for r in MAXIMUM)}


def ij(s):
    (_, i), = [x for x in s if x[0] == "a"]
    (_, j), = [x for x in s if x[0] == "b"]
    return i, j


GRID = {(ij(p), ij(q)) for p, q in COVERS}
assert GRID == {((i, j), (i + 1, j)) for i in (1, 2) for j in (1, 2, 3)} | \
    {((i, j), (i, j + 1)) for i in (1, 2, 3) for j in (1, 2)}


def at(i, j):
    return (1.2 * (i - j), 0.9 * (i + j - 2))


ALT = ("Nine dots in a square grid that stands on a corner, with the set of a_1 and b_1 at the bottom and the set of "
       "a_3 and b_3 at the top. Each dot is labeled with its set of a_i and b_j. Going up and to the right raises i, "
       "and going up and to the left raises j. Lines join the dots that differ by one step in i or in j.")


@figure("d13-dlw-maximum", size=(3.2, 2.4), aspect="equal", alt=ALT)
def maximum(c):
    for (p, q) in sorted(GRID):
        c.segment(at(*p), at(*q), color="ink", width=0.6)
    for s in MAXIMUM:
        i, j = ij(s)
        c.point(at(i, j), label=rf"\{{a_{i}, b_{j}\}}", pos="above", size="scriptsize", r=2.2, gap=7.5, halo=True)
