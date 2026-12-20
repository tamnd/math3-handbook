"""D2, Chapter 4, fig:qan-chains. The subspaces of F_2^3 ordered by inclusion, and one maximal chain.

Bottom row: the zero subspace. Second row: the 7 lines, named by a nonzero vector. Third row: the 7 planes, the plane
a^perp being the set of x with a . x = 0. Top: the whole space. An edge joins two subspaces when the lower one lies in
the upper one and has dimension one less. The method: the program builds the subspaces, checks that each line lies in
3 planes and each plane holds 3 lines, and counts the maximal chains from bottom to top: 1 . 7 . 3 = 21 = [3]_2!.
"""

from itertools import product

from mhb.figlib import FULL, figure, style

VEC = [v for v in product((0, 1), repeat=3) if any(v)]


def dot(a, v):
    return sum(x * y for x, y in zip(a, v)) % 2


ORDER = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)]
assert sorted(ORDER) == sorted(VEC)
EDGES = [(v, a) for v in ORDER for a in ORDER if dot(a, v) == 0]
assert len(EDGES) == 21
assert all(sum(1 for e in EDGES if e[0] == v) == 3 for v in ORDER)
assert all(sum(1 for e in EDGES if e[1] == a) == 3 for a in ORDER)
CHAINS = len(ORDER) * 3
assert CHAINS == 1 * 3 * 7
HOT = ((1, 0, 0), (0, 0, 1))  # the line through 100 in the plane x_3 = 0 ... the plane (001)^perp
assert dot(HOT[1], HOT[0]) == 0

ALT = ("A Hasse diagram in four rows: the zero space at the bottom, seven lines named 100, 010, 001, 110, 101, 011, 111 "
       "above it, seven planes named by the same vectors with a perp sign above those, and the whole space at the "
       "top. Each line is joined to three planes. One path from bottom to top through the line 100 and the plane "
       "001-perp is coloured.")

W = 1.25


def name(v):
    return "".join(map(str, v))


@figure("d2-qan-chains", size=(FULL, 2.4), alt=ALT)
def chains(c):
    bot, top = (3 * W, 0), (3 * W, 3.3)
    p1 = {v: (i * W, 1.1) for i, v in enumerate(ORDER)}
    p2 = {a: (i * W, 2.2) for i, a in enumerate(ORDER)}
    for v in ORDER:
        hot = v == HOT[0]
        c.segment(bot, p1[v], color="accent" if hot else "light", width=style.VECTOR if hot else style.CTRL)
    for v, a in EDGES:
        hot = (v, a) == HOT
        c.segment(p1[v], p2[a], color="accent" if hot else "light", width=style.VECTOR if hot else style.CTRL)
    for a in ORDER:
        hot = a == HOT[1]
        c.segment(p2[a], top, color="accent" if hot else "light", width=style.VECTOR if hot else style.CTRL)
    c.point(bot)
    c.label(bot, r"\{0\}", pos="below", size="footnotesize")
    c.point(top)
    c.label(top, r"\mathbb{F}_2^3", pos="above", size="footnotesize")
    for v in ORDER:
        c.point(p1[v])
        c.label(p1[v], rf"\langle {name(v)} \rangle", pos="left" if v == ORDER[0] else 16, size="scriptsize",
                gap=2.2 if v == ORDER[0] else 3.6)
        c.point(p2[v])
        c.label(p2[v], rf"{name(v)}^{{\perp}}", pos="left" if v == ORDER[0] else "right", size="scriptsize")
