"""G14, Chapter 5, fig:sdua-koszul. The Koszul complex of f_1, f_2 and its dual, as two squares of arrows.

The program checks that the two paths through the middle cancel, for random values of f_1 and f_2.
"""

import random

from mhb.figlib import FULL, figure

FIRST = {1: (-1, 2), 2: (1, 1)}        # the entry at e_j of the map A -> A^2, as (sign, index): -f_2 and f_1
SECOND = {1: (1, 1), 2: (1, 2)}        # the entry at e_j of the map A^2 -> A: f_1 and f_2
rng = random.Random(5)
for _ in range(20):
    f = {1: rng.randint(-9, 9), 2: rng.randint(-9, 9)}
    assert sum(FIRST[j][0] * f[FIRST[j][1]] * SECOND[j][0] * f[SECOND[j][1]] for j in (1, 2)) == 0


def name(entry):
    return ("-" if entry[0] < 0 else "") + f"f_{entry[1]}"


ALT = ("Two diamonds of arrows. Left: from A on the left to Ae_1 above and Ae_2 below, with the labels -f_2 and f_1, "
       "and from there to A on the right, with the labels f_1 and f_2. Right: the same diamond for N with the same "
       "four labels, and all arrows go from right to left.")


@figure("g14-sdua-koszul", size=(FULL, 1.95), alt=ALT)
def koszul(c):
    w, h = 2.35, 1.1
    for o, ring, dual in ((0.0, "A", False), (6.9, "N", True)):
        at = {"l": (o, 0), 1: (o + w, h), 2: (o + w, -h), "r": (o + 2 * w, 0)}
        c.label(at["l"], ring, pos="center")
        c.label(at["r"], ring, pos="center")
        for j in (1, 2):
            c.label(at[j], ring + f"e_{j}" + (r"^\ast" if dual else ""), pos="center")
            for a, b, entry in (("l", j, FIRST[j]), (j, "r", SECOND[j])):
                (x, y), (u, v) = at[a], at[b]
                p, q = ((x + s * (u - x), y + s * (v - y)) for s in ((0.16, 0.8) if a == "l" else (0.2, 0.84)))
                color = "series2" if entry[0] < 0 else "ink"
                c.arrow(*((q, p) if dual else (p, q)), width=0.9, color=color)
                side = ("above " if j == 1 else "below ") + ("left" if a == "l" else "right")
                c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), name(entry), pos=side, size="small", color=color)
