"""A3, Chapter 4, fig:act-class-equation-bars. The class equations of D6 and S4 as bars.

The program computes the conjugacy classes of D6 (the symmetries of a regular hexagon, as permutations of its corners)
and of S4, and checks the sizes: 1, 1, 2, 2, 3, 3 for D6 and 1, 3, 6, 6, 8 for S4. Each size divides the order of
the group, and the sizes add up to 12 and to 24.
"""

import itertools

from mhb.figlib import FULL, figure, tint


def mul(p, q):
    return tuple(p[q[i]] for i in range(len(q)))


def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def closure(gens):
    n = len(gens[0])
    g = {tuple(range(n))}
    todo = list(g)
    while todo:
        x = todo.pop()
        for s in gens:
            y = mul(s, x)
            if y not in g:
                g.add(y)
                todo.append(y)
    return g


def class_sizes(g):
    done, sizes = set(), []
    for x in sorted(g):
        if x in done:
            continue
        cl = {mul(h, mul(x, inv(h))) for h in g}
        done |= cl
        sizes.append(len(cl))
    return sorted(sizes)


D6 = closure([(1, 2, 3, 4, 5, 0), (0, 5, 4, 3, 2, 1)])
S4 = set(itertools.permutations(range(4)))
SIZES = {"D6": class_sizes(D6), "S4": class_sizes(S4)}
assert len(D6) == 12 and SIZES["D6"] == [1, 1, 2, 2, 3, 3]
assert SIZES["S4"] == [1, 3, 6, 6, 8]
for name, g in (("D6", D6), ("S4", S4)):
    assert sum(SIZES[name]) == len(g) and all(len(g) % s == 0 for s in SIZES[name])
COLS = ["ink", "series1", "series2", "series3", "series4", "series5"]

ALT = ("Two horizontal bars cut into pieces. The bar of D6 has length 12 and pieces 1, 1, 2, 2, 3, 3; the first two "
       "pieces, dark, are the center. The bar of S4 has length 24 and pieces 1, 3, 6, 6, 8; the first piece, dark, "
       "is the center.")


@figure("a3-act-class-equation-bars", size=(FULL, 1.3), alt=ALT)
def bars(c):
    u = 0.2
    for row, (name, order) in enumerate((("D6", 12), ("S4", 24))):
        y = 1.2 - 1.2 * row
        x = 0.0
        center = 2 if name == "D6" else 1
        for k, s in enumerate(SIZES[name]):
            col = "ink" if k < center else COLS[k % len(COLS)]
            c.polygon([(x, y), (x + s * u, y), (x + s * u, y + 0.6), (x, y + 0.6)], color="white", width=0.8,
                      fill=tint(col, 0.25 if k < center else 0.7))
            c.label((x + s * u / 2, y + 0.3), str(s), pos="center", size="scriptsize",
                    color="white" if k < center else "ink")
            x += s * u
        c.label((-0.1, y + 0.3), "D_6" if name == "D6" else "S_4", pos="left", size="footnotesize")
        c.label((x + 0.1, y + 0.3), rf"= {order}", pos="right", size="footnotesize")
