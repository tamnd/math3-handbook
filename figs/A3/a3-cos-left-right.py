"""A3, Chapter 2, fig:cos-left-right. The left and the right cosets of H = <(1 2)> in S_3.

The six elements of S_3 sit at the same six places in both panels. The left cosets gH and the right cosets Hg are found
by multiplying out, permutations composed from right to left. Each coset is drawn as a line through its two elements in
its own colour. The program checks that H is the only set that is both a left and a right coset.
"""

import math

from mhb.figlib import FULL, figure

N = 3
E = (0, 1, 2)


def mul(p, q):
    return tuple(p[q[i]] for i in range(N))        # first q, then p


def cyc(s):
    p = list(E)
    for i, x in enumerate(s):
        p[x - 1] = s[(i + 1) % len(s)] - 1
    return tuple(p)


T = cyc((1, 2))
H = [E, T]
NAMES = {E: "e", T: r"(1\,2)", cyc((1, 3)): r"(1\,3)", cyc((2, 3)): r"(2\,3)", cyc((1, 2, 3)): r"(1\,2\,3)",
         cyc((1, 3, 2)): r"(1\,3\,2)"}
G = list(NAMES)
assert len(set(G)) == 6


def family(left):
    out = []
    for g in G:
        c = frozenset(mul(g, h) if left else mul(h, g) for h in H)
        if c not in out:
            out.append(c)
    return out


LEFT, RIGHT = family(True), family(False)
assert len(LEFT) == len(RIGHT) == 3
assert [c for c in LEFT if c in RIGHT] == [frozenset(H)]

# Order the places so that each left coset is a pair of neighbours in two columns.
ORDER = [x for c in LEFT for x in sorted(c, key=lambda p: p != min(c, key=lambda q: NAMES[q]))]
POS = {x: ((i // 2) * 0.95, 0.0 if i % 2 == 0 else -1.0) for i, x in enumerate(ORDER)}
COLS = ["series1", "series2", "series3"]

ALT = ("Two panels with the same six permutations of S3 in three columns of two. In the left panel the two "
       "elements of each column are joined by a line, in three colours: the left cosets of the subgroup generated "
       "by (1 2). In the right panel the first column is still joined, but the other two lines cross between the "
       "columns: the right cosets.")


def panel(c, fam):
    for i, co in enumerate(fam):
        a, b = sorted(co, key=lambda p: POS[p])
        c.segment(POS[a], POS[b], color=COLS[i], width=2.2)
    for x, p in POS.items():
        col = next(COLS[i] for i, co in enumerate(fam) if x in co)
        c.point(p, color=col, r=2.6)
        c.label(p, NAMES[x], pos="above" if p[1] == 0 else "below", size="footnotesize", gap=4)


@figure("a3-cos-left-right", size=(FULL, 1.6), panels=2, alt=ALT)
def left_right(a, b):
    panel(a, LEFT)
    a.caption = r"left cosets $gH$"
    panel(b, RIGHT)
    b.caption = r"right cosets $Hg$"
