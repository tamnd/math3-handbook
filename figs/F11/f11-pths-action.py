"""F11, Chapter 2, fig:pths-action. The action groupoid of S_3 acting on itself by conjugation.

The objects are the six permutations of {1, 2, 3}, and an arrow from x to y is a g with g x g^-1 = y. The program
computes all arrows, the components (the conjugacy classes), the number of arrows between any two objects and the
order of each loop group (the centralizer). It checks the counts of the caption: three components of sizes 1, 3, 2,
two arrows each way between two transpositions, three between the two 3-cycles, loop groups of orders 6, 2, 3,
the size of each component times the order of its loop groups equal to 6, and 1/6 + 1/2 + 1/3 = 1.
"""

from fractions import Fraction

import numpy as np

from f11pths import compose, cycles, inverse, perms
from mhb.figlib import figure

W, H = 4.8, 2.0
G = perms(3)


def act(g, x):
    return compose(compose(g, x), inverse(g))


ARROWS = {(x, y): [g for g in G if act(g, x) == y] for x in G for y in G}
COMPS = []
for x in G:
    if not any(x in comp for comp in COMPS):
        COMPS.append(sorted({act(g, x) for g in G}, key=lambda y: (sum(y[i] != i for i in range(3)), y)))
LOOPS = {x: len(ARROWS[(x, x)]) for x in G}
assert sorted(len(comp) for comp in COMPS) == [1, 2, 3]
for comp in COMPS:
    assert all(len(ARROWS[(x, y)]) == LOOPS[x] for x in comp for y in comp)
    assert len(comp) * LOOPS[comp[0]] == len(G)                  # orbit times stabilizer
assert {len(comp): LOOPS[comp[0]] for comp in COMPS} == {1: 6, 3: 2, 2: 3}
assert sum(Fraction(1, LOOPS[comp[0]]) for comp in COMPS) == 1
assert all(len(ARROWS[(x, y)]) == 0 for x in G for y in G if not any(x in k and y in k for k in COMPS))

E = [x for x in G if LOOPS[x] == 6][0]
T = [x for x in G if LOOPS[x] == 2]
C = [x for x in G if LOOPS[x] == 3]
POS = {E: (0.5, 1.0)}
for k, x in enumerate(T):
    a = np.radians(90 + 120 * k)
    POS[x] = (2.25 + 0.62 * np.cos(a), 0.92 + 0.62 * np.sin(a))
POS[C[0]], POS[C[1]] = (4.05, 1.5), (4.05, 0.45)
NAME_POS = {E: "above", T[0]: "above", T[1]: "below left", T[2]: "below right", C[0]: "above", C[1]: "below"}
ORDER_POS = {E: "below", T[0]: "right", T[1]: "left", T[2]: "right", C[0]: "right", C[1]: "right"}
ALT = ("Six dots in three groups with no lines between the groups. On the left one dot e, marked 6. In the middle "
       "three dots, the transpositions (1 2), (1 3) and (2 3), at the corners of a triangle with a line between each "
       "two of them, each marked 2. On the right two dots, the 3-cycles (1 2 3) and (1 3 2), joined by a line, each "
       "marked 3.")


@figure("f11-pths-action", size=(W, H), alt=ALT)
def action(c):
    c.view(0, W, 0, H)
    for comp in COMPS:
        for i, x in enumerate(comp):
            for y in comp[i + 1:]:
                a, b = np.asarray(POS[x]), np.asarray(POS[y])
                d = (b - a) / np.hypot(*(b - a))
                c.segment(a + 0.1 * d, b - 0.1 * d, color="series1", width=0.8)
    for x in G:
        c.point(POS[x], cycles(x), pos=NAME_POS[x], size="footnotesize")
        c.label(POS[x], str(LOOPS[x]), pos=ORDER_POS[x], color="muted", size="scriptsize", gap=4.0)
