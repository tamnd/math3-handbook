"""A3, Chapter 5, fig:syl-s4-two-subgroups. The three Sylow 2-subgroups of S4.

A Sylow 2-subgroup of S4 has order 8. Each is the symmetry group of a square whose corners carry the labels 1 to 4
in some cyclic order, and it keeps the pair of diagonals of that square. There are three ways to split {1,2,3,4} into
two pairs, so three squares and three subgroups. The program builds the dihedral group of each square as
permutations of the labels, checks that each has order 8, that they are distinct and conjugate, and that they are all
the subgroups of order 8 of S4.
"""

import itertools

from mhb.figlib import FULL, figure

S4 = list(itertools.permutations(range(4)))


def mul(p, q):
    return tuple(p[q[i]] for i in range(4))


def inv(p):
    r = [0] * 4
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def closure(gens):
    g = {tuple(range(4))}
    while True:
        new = {mul(a, b) for a in g for b in gens} | g
        if new == g:
            return frozenset(g)
        g = new


def square_group(order):
    a, b, cc, d = order  # corners in cyclic order
    rot = [0] * 4
    for i, j in zip(order, order[1:] + order[:1]):
        rot[i] = j
    ref = list(range(4))
    ref[b], ref[d] = d, b
    return closure([tuple(rot), tuple(ref)])


SQUARES = [(0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3)]
GROUPS = [square_group(o) for o in SQUARES]
assert all(len(g) == 8 for g in GROUPS) and len(set(GROUPS)) == 3
ALL8 = {closure(list(s)) for s in itertools.combinations(S4, 2)}
assert {g for g in ALL8 if len(g) == 8} == set(GROUPS)
for g in GROUPS:
    assert {frozenset(mul(mul(x, h), inv(x)) for h in g) for x in S4} == set(GROUPS)

ALT = ("Three squares. The corners of the first are labelled 1, 2, 3, 4 in order round the square, of the second "
       "1, 2, 4, 3, and of the third 1, 3, 2, 4. The diagonals are drawn dashed: they pair 1 with 3 and 2 with 4 in the "
       "first square, 1 with 4 and 2 with 3 in the second, and 1 with 2 and 3 with 4 in the third. Under each square "
       "is the group of its symmetries, a copy of D4 in S4.")


@figure("a3-syl-s4-two-subgroups", size=(FULL, 1.9), panels=3, alt=ALT)
def squares(*cs):
    corners = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
    pairs = []
    for c, order in zip(cs, SQUARES):
        for i in range(4):
            c.segment(corners[i], corners[(i + 1) % 4], color="ink", width=0.9)
        c.segment(corners[0], corners[2], color="series1", width=0.7, dash="dashed")
        c.segment(corners[1], corners[3], color="series2", width=0.7, dash="dashed")
        for i, lab in enumerate(order):
            c.point(corners[i], color="ink", r=1.6)
            c.label(corners[i], str(lab + 1), pos="above right" if i == 0 else
                    "above left" if i == 1 else "below left" if i == 2 else "below right", size="footnotesize")
        d1 = f"\\{{{order[0] + 1},{order[2] + 1}\\}}"
        d2 = f"\\{{{order[1] + 1},{order[3] + 1}\\}}"
        c.caption = f"diagonals ${d1}, {d2}$"
