"""A6, Chapter 11, fig:artw-dimensions. D_4 and Q_8 have the same complex group algebra C^4 x M_2(C).

Each row lists the class sizes of the group, 1 + 1 + 2 + 2 + 2 = 8, and the block sizes of C[G], 1 + 1 + 1 + 1 + 4. The
program builds D_4 as a group of permutations of 4 points and Q_8 as one of 8 points, computes the conjugacy classes,
checks that both have 5 classes of these sizes, that 8 as a sum of 5 squares with one term 1 is only 1 + 1 + 1 + 1 + 4,
and that D_4 has 5 elements of order 2 while Q_8 has 1, so the groups are not isomorphic.
"""

from itertools import product

from mhb.figlib import FULL, figure


def close(gens):
    n = len(gens[0])
    group = {tuple(range(n))}
    todo = list(group)
    while todo:
        g = todo.pop()
        for h in gens:
            k = tuple(g[h[i]] for i in range(n))
            if k not in group:
                group.add(k)
                todo.append(k)
    return group


def comp(g, h):
    return tuple(g[h[i]] for i in range(len(h)))


def inv(g):
    out = [0] * len(g)
    for i, v in enumerate(g):
        out[v] = i
    return tuple(out)


def classes(group):
    left, out = set(group), []
    while left:
        g = left.pop()
        cl = {comp(comp(h, g), inv(h)) for h in group}
        left -= cl
        out.append(len(cl))
    return sorted(out)


def order2(group):
    e = tuple(range(len(next(iter(group)))))
    return sum(1 for g in group if g != e and comp(g, g) == e)


D4 = close([(1, 2, 3, 0), (0, 3, 2, 1)])
U = ["1", "i", "j", "k"]
TAB = {("1", x): (1, x) for x in U} | {(x, "1"): (1, x) for x in U} | {(x, x): (-1, "1") for x in "ijk"}
TAB |= {("i", "j"): (1, "k"), ("j", "k"): (1, "i"), ("k", "i"): (1, "j"),
        ("j", "i"): (-1, "k"), ("k", "j"): (-1, "i"), ("i", "k"): (-1, "j")}
ELTS = [(s, u) for s in (1, -1) for u in U]


def left_mult(g):
    return tuple(ELTS.index((g[0] * h[0] * TAB[(g[1], h[1])][0], TAB[(g[1], h[1])][1])) for h in ELTS)


Q8 = close([left_mult((1, "i")), left_mult((1, "j"))])
assert len(D4) == len(Q8) == 8
assert classes(D4) == classes(Q8) == [1, 1, 2, 2, 2]
assert order2(D4) == 5 and order2(Q8) == 1
SPLITS = {tuple(sorted(t)) for t in product(range(1, 3), repeat=5) if 1 in t and sum(x * x for x in t) == 8}
assert SPLITS == {(1, 1, 1, 1, 2)}

ALT = ("Two rows, for D 4 and for Q 8. In each row, the left part shows the class sizes 1, 1, 2, 2, 2 as bars, and "
       "the right part shows the blocks of the complex group algebra: four 1 by 1 squares and one 2 by 2 square. The "
       "two rows look the same. A note says that D 4 has 5 elements of order 2 and Q 8 has 1.")


@figure("a6-artw-dimensions", size=(FULL, 2.4), alt=ALT)
def dimensions(c):
    s = 0.45
    for row, (name, grp) in enumerate((("D_4", D4), ("Q_8", Q8))):
        y = -row * 1.5
        c.label((-0.3, y + s), name, pos="left", size="footnotesize")
        x = 0.0
        for size in classes(grp):
            c.region([(x, y), (x + size * s, y), (x + size * s, y + s), (x, y + s)], color="series1", k=0.8,
                     edge="series1")
            c.label((x + size * s / 2, y + s / 2), str(size), pos="center", size="scriptsize")
            x += size * s + 0.08
        x = 5.2
        for b in (1, 1, 1, 1, 2):
            c.region([(x, y), (x + b * s, y), (x + b * s, y + b * s), (x, y + b * s)], color="series2", k=0.8,
                     edge="series2")
            x += b * s + 0.08
        c.label((x + 0.2, y + s), rf"\text{{{order2(grp)} element{'s' if order2(grp) > 1 else ''} of order }}2",
                pos="right", size="scriptsize", color="muted")
    c.label((2.0, 1.25), r"\text{class sizes}", pos="center", size="scriptsize", color="series1")
    c.label((6.6, 1.25), r"\mathbb{C}[G] \cong \mathbb{C}^4 \times M_2(\mathbb{C})", pos="center",
            size="scriptsize", color="series2")
