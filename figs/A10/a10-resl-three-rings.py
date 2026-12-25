"""A10, Chapter 3, fig:resl-three-rings. The module Z/2 resolved by free modules over Z, over Z/4 and over Z[C_2].

Each row ends in Z/2 -> 0. The ranks stand under the free terms. The program checks that the row over Z/4 is exact, and that
the maps of the row over Z[C_2] have the composite 0 and are exact in a box of small elements.
"""

from itertools import product

from mhb.figlib import FULL, figure

Z4 = range(4)
assert {x for x in Z4 if 2 * x % 4 == 0} == {2 * x % 4 for x in Z4} == {x for x in Z4 if x % 2 == 0}


def mul(a, b):
    return (a[0] * b[0] + a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def d(n, a, b):
    """The map d_n on R^2, for R = Z[C_2] with the elements (u, v) = u + vg."""
    s = 1 if n % 2 == 0 else -1
    last = add(mul((2, 0), a), mul((1, s if n > 1 else -1), b))
    return (last,) if n == 1 else (mul((-1, s), a), last)


BOX = list(product(range(-2, 3), repeat=2))
WIDE = list(product(range(-4, 5), repeat=2))
for n in (1, 2, 3):
    image = {d(n + 1, a, b) for a in WIDE for b in WIDE}
    kernel = {(a, b) for a in BOX for b in BOX if not any(x for y in d(n, a, b) for x in y)}
    assert kernel <= image and all(not any(x for y in d(n, *v) for x in y) for v in image)

ALT = ("Three rows of arrows that end in Z modulo 2 and 0 on the right. Over the integers the row has two free terms of rank "
       "1 and starts with 0. Over Z modulo 4 all free terms have rank 1, and the row goes on to the left without end. "
       "Over the group ring R of a group with two elements the terms have the ranks 2, 2 and 1 from left to right, and "
       "the row goes on to the left without end.")

X = [0.0, 1.4, 2.8, 4.2]
G = 0.3
ROWS = [
    (2.0, r"\text{over }\mathbb{Z}", ["0", r"\mathbb{Z}", r"\mathbb{Z}"], [None, 1, 1], ["", "2", ""]),
    (1.0, r"\text{over }\mathbb{Z}/4", [r"\mathbb{Z}/4"] * 3, [1, 1, 1], ["2", "2", ""]),
    (0.0, r"\text{over }R", ["R^2", "R^2", "R"], [2, 2, 1], ["d_2", "d_1", ""]),
]


@figure("a10-resl-three-rings", size=(FULL, 2.3), alt=ALT)
def three_rings(c):
    for y, name, terms, ranks, maps in ROWS:
        c.label((-2.0, y), name, pos="center", color="muted")
        for x, t, r in zip(X, terms, ranks):
            c.label((x, y), t, pos="center")
            if r:
                c.label((x, y - 0.32), str(r), pos="center", color="accent", size="footnotesize")
        c.label((X[3], y), r"\mathbb{Z}/2", pos="center")
        c.arrow((X[3] + G + 0.05, y), (X[3] + 0.95, y), width=0.7)
        c.label((X[3] + 1.1, y), "0", pos="center")
        for k in range(3):
            c.arrow((X[k] + G, y), (X[k + 1] - G, y), width=0.7, label=maps[k] or None, pos="above", at=0.5)
        if ranks[0]:
            c.arrow((X[0] - 0.9, y), (X[0] - G, y), width=0.7)
            c.label((X[0] - 1.1, y), r"\cdots", pos="center")
