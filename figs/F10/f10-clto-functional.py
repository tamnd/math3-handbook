"""F10, Chapter 10, fig:clto-functional. Three relations from a set of four points to a set of three points.

A relation theta from X to Y is an arrow of the syntactic category when it is total (each x has a partner) and
single-valued (no x has two partners). The first relation has both properties, the second leaves the point x4 with
no partner, and the third gives x2 two partners. The program checks the two properties for each relation.
"""

from mhb.figlib import FULL, figure

X = [1, 2, 3, 4]
Y = [1, 2, 3]
RELATIONS = [
    {(1, 1), (2, 1), (3, 2), (4, 3)},
    {(1, 1), (2, 2), (3, 3)},
    {(1, 2), (2, 1), (2, 3), (3, 3), (4, 3)},
]


def total(r):
    return all(any((x, y) in r for y in Y) for x in X)


def single_valued(r):
    return all(sum((x, y) in r for y in Y) <= 1 for x in X)


assert [total(r) for r in RELATIONS] == [True, False, True]
assert [single_valued(r) for r in RELATIONS] == [True, True, False]
assert all(x in X and y in Y for r in RELATIONS for x, y in r)

TITLES = ["a function", "not total", "not single-valued"]
BAD = [set(), {(4, None)}, {(2, 1), (2, 3)}]

ALT = ("Three panels. In each, four points x 1 to x 4 on the left and three points y 1 to y 3 on the right, with "
       "lines for the pairs of the relation. The first relation is a function. In the second the point x 4 has no "
       "line. In the third the point x 2 has lines to y 1 and y 3.")


def py(i, n):
    return 0.45 * ((n + 1) / 2 - i)


@figure("f10-clto-functional", size=(FULL * 0.85, 1.6), panels=3, alt=ALT)
def functional(*cs):
    for c, r, title, bad in zip(cs, RELATIONS, TITLES, BAD):
        c.view(-0.55, 1.75, -1.05, 1.05)
        for x, y in sorted(r):
            hot = (x, y) in bad
            c.segment((0.08, py(x, 4)), (1.12, py(y, 3)), color="accent" if hot else "muted",
                      width=1.0 if hot else 0.6)
        for x in X:
            lone = (x, None) in bad
            c.point((0.0, py(x, 4)), label=f"x_{x}", pos="left", r=1.8, color="accent" if lone else "ink",
                    size="scriptsize")
        for y in Y:
            c.point((1.2, py(y, 3)), label=f"y_{y}", pos="right", r=1.8, size="scriptsize")
        c.text((0.6, -0.92), title, pos="center", size="scriptsize")
