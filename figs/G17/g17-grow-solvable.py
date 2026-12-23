"""G17, Chapter 3, fig:grow-solvable.

The strings t v^e1 t v^e2 ... t v^en in the group Z^2 x| Z of the matrix M with the rows (2, 1) and (1, 1), for v =
(1, 0). The string is (e1 M v + ... + en M^n v) t^n. (a) The binary tree of the choices for n = 3, with the 8 sums.
(b) The 64 sums for n = 6 and the line of the eigenvector of the larger eigenvalue.
"""

import itertools
import math

from mhb.figlib import FULL, figure


def apply(v):
    return 2 * v[0] + v[1], v[0] + v[1]


POWERS = [apply((1, 0))]
while len(POWERS) < 6:
    POWERS.append(apply(POWERS[-1]))
assert POWERS == [(2, 1), (5, 3), (13, 8), (34, 21), (89, 55), (233, 144)]


def total(choice):
    return tuple(sum(e * p[i] for e, p in zip(choice, POWERS)) for i in (0, 1))


SUMS = [total(c) for c in itertools.product((0, 1), repeat=6)]
assert len(set(SUMS)) == 64 and max(SUMS) == (376, 232)
PHI = (1 + math.sqrt(5)) / 2                          # M (phi, 1) = phi^2 (phi, 1)
assert max(abs(x - PHI * y) for x, y in SUMS) < 1.0   # near the line x = phi y
HEIGHT = {(): 0.0}                                    # the heights of the vertices of the tree
for depth in (1, 2, 3):
    for c in itertools.product((0, 1), repeat=depth):
        HEIGHT[c] = HEIGHT[c[:-1]] + (1 if c[-1] else -1) * 4.0 / 2 ** depth
STEP = 2.1
ALT = ("On the left a binary tree with three levels that grows to the right. The upper edges add Mv, M squared v and M "
       "cubed v, the lower edges add 0, and the eight ends have the pairs (0, 0), (13, 8), (5, 3), (18, 11), (2, 1), "
       "(15, 9), (7, 4), (20, 12). On the right 64 dots in small groups along a line through 0.")


@figure("g17-grow-solvable", size=(FULL, 2.6), panels=2, share=False, ratios=(1, 1.15), alt=ALT)
def solvable(a, b):
    for c, y in HEIGHT.items():
        if c:
            a.path([((len(c) - 1) * STEP, HEIGHT[c[:-1]]), (len(c) * STEP, y)], color="accent" if c[-1] else "muted",
                   width=1.2)
    for c, y in HEIGHT.items():
        a.point((len(c) * STEP, y), r=1.8)
        if len(c) == 3:
            a.label((3 * STEP, y), "({}, {})".format(*total(c)), pos="right", size="footnotesize", gap=4)
    for depth, name in ((1, "Mv"), (2, "M^2v"), (3, "M^3v")):
        top, before = HEIGHT[(1,) * depth], HEIGHT[(1,) * (depth - 1)]
        a.label(((depth - 0.5) * STEP, (top + before) / 2), name, pos="above left", size="footnotesize",
                color="accent", gap=1.5)
        low, before = HEIGHT[(0,) * depth], HEIGHT[(0,) * (depth - 1)]
        a.label(((depth - 0.5) * STEP, (low + before) / 2), "0", pos="below left", size="footnotesize", color="muted",
                gap=1.5)
    b.axes(0, 380, 0, 240, xlabel="p", ylabel="q", xticks=[100, 200, 300], yticks=[100, 200], over=22)
    b.path([(0, 0), (385, 385 / PHI)], color="muted", width=0.6)
    b.scatter(SUMS, color="accent", r=1.5)
