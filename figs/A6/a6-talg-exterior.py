"""A6, Chapter 8, fig:talg-exterior. The products e_S ^ e_T in the exterior algebra of R^3.

(a) An 8 by 8 table. Row e_S and column e_T run over the blades 1, e_1, e_2, e_3, e_12, e_13, e_23, e_123, with
the subsets S, T of {1, 2, 3} by size. A cell is blank when S and T meet. Otherwise it holds e_{S u T} with the sign (-1)^N, N the number of pairs s in S, t in T with s > t; the cells
with a minus sign are in the accent colour. (b) The eight subsets at the corners of a cube, an edge joining two sets
that differ in one element. The program computes the signs by sorting the factors with swaps, and checks them
against the count of pairs.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

SETS = [frozenset(c) for k in range(4) for c in combinations((1, 2, 3), k)]


def name(s):
    return "".join(str(i) for i in sorted(s)) or r"\varnothing"


def blade(s):
    return "e_{" + "".join(str(i) for i in sorted(s)) + "}" if s else "1"


def sort_sign(word):
    w, sign = list(word), 1
    for i in range(len(w)):
        for j in range(len(w) - 1 - i):
            if w[j] > w[j + 1]:
                w[j], w[j + 1] = w[j + 1], w[j]
                sign = -sign
    return sign


def pairs(s, t):
    return sum(1 for a in s for b in t if a > b)


for s in SETS:
    for t in SETS:
        if not s & t:
            assert sort_sign(sorted(s) + sorted(t)) == (-1) ** pairs(s, t)
assert sort_sign([2, 1, 3]) == -1 and sort_sign([3, 1, 2]) == 1

ALT = ("Two panels. Left: a table of eight rows and eight columns, both labelled by the blades 1, e 1, e 2, e 3, e 12, "
       "e 13, e 23 and e 123. A cell is blank when the two index sets meet, and otherwise holds the blade of their "
       "union with a sign. For example row e 2, column e 13 holds minus e 123, and row e 3, column e 12 holds plus "
       "e 123. The minus signs are in the "
       "accent colour. Right: the eight subsets at the corners of a cube, from the empty set at the bottom to 123 "
       "at the top, each edge joining sets that differ in one element.")

D = 0.62
CUBE = {1: (1.0, 0.0), 2: (0.45, 0.42), 3: (0.0, 1.0)}


def corner(s):
    return (sum(CUBE[i][0] for i in s) * 1.5, sum(CUBE[i][1] for i in s) * 1.5)


@figure("a6-talg-exterior", size=(FULL, 2.9), panels=2, share=False, ratios=(2.1, 1), alt=ALT)
def exterior(a, b):
    n = len(SETS)
    a.label((-D * 0.2, D * 0.9), r"\wedge", pos="center", size="footnotesize", color="muted")
    for j, t in enumerate(SETS):
        a.label((D * (j + 1), D * 0.9), blade(t), pos="center", size="scriptsize", color="muted")
    a.segment((D * 0.35, D * 0.5), (D * (n + 0.6), D * 0.5), color="muted", width=0.4)
    a.segment((D * 0.35, D * 0.5), (D * 0.35, -D * (n - 0.4)), color="muted", width=0.4)
    for i, s in enumerate(SETS):
        y = -D * i
        a.label((-D * 0.2, y), blade(s), pos="center", size="scriptsize", color="muted")
        for j, t in enumerate(SETS):
            if s & t:
                continue
            sign = (-1) ** pairs(s, t)
            text = ("+" if sign > 0 else "-") + blade(s | t)
            if not s | t:
                text = "1"
            a.label((D * (j + 1), y), text, pos="center", size="scriptsize",
                    color="accent" if sign < 0 else "ink")

    for s in SETS:
        for i in (1, 2, 3):
            if i not in s:
                b.segment(corner(s), corner(s | {i}), color="light", width=0.6)
    for s in SETS:
        b.point(corner(s), r=1.6)
        b.label(corner(s), name(s), pos="left" if 1 not in s else "right", size="scriptsize")
