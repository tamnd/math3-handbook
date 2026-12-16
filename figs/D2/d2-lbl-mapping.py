"""D2, Chapter 8, fig:lbl-mapping. The functional graph of a mapping of [12].

The method: the mapping is f = (3, 7, 7, 5, 5, 11, 11, 4, 1, 6, 3, 3) in one-line notation. The program finds the
cyclic points as the points i with f^k(i) = i for some k <= 12, and the root of the tree of each point as the first
cyclic point on its path. It checks that the cyclic points are 3, 5, 7, 11, that 3 -> 7 -> 11 -> 3 is a cycle and 5
is fixed, that the trees are {1, 9, 12} on 3, {2} on 7, {6, 10} on 11 and {4, 8} on 5, and that there are two
components. Each tree gets a series colour, and the arcs of the cycles are ink.
"""

from mhb.figlib import FULL, figure, style

F = {i + 1: v for i, v in enumerate([3, 7, 7, 5, 5, 11, 11, 4, 1, 6, 3, 3])}


def it(i, k):
    for _ in range(k):
        i = F[i]
    return i


CYCLIC = sorted(i for i in F if any(it(i, k) == i for k in range(1, 13)))
assert CYCLIC == [3, 5, 7, 11]
assert (F[3], F[7], F[11], F[5]) == (7, 11, 3, 5)


def root(i):
    while i not in CYCLIC:
        i = F[i]
    return i


TREES = {r: sorted(i for i in F if root(i) == r and i != r) for r in CYCLIC}
assert TREES == {3: [1, 9, 12], 5: [4, 8], 7: [2], 11: [6, 10]}
COL = {3: "series1", 7: "series2", 11: "series3", 5: "series4"}

POS = {3: (1.0, 1.0), 7: (0.2, 0.0), 11: (1.8, 0.0),
       1: (0.4, 1.9), 9: (0.4, 2.8), 12: (1.6, 1.9),
       2: (-0.75, -0.45),
       6: (2.75, -0.45), 10: (3.7, -0.9),
       5: (5.6, 0.3), 4: (5.6, 1.3), 8: (5.6, 2.3)}

ALT = ("Twelve numbered nodes with one arrow out of each. On the left, a triangle of arrows 3 to 7, 7 to 11 and 11 "
       "to 3. Above 3, the nodes 1 and 12 point to 3, and 9 points to 1. Node 2 points to 7. Node 6 points to 11, "
       "and 10 points to 6. On the right, node 5 has a loop, 4 points to 5 and 8 points to 4. The four trees hanging "
       "from 3, 7, 11 and 5 each have their own colour.")

R = 0.22


def colour(i):
    return COL[root(i)]


def shorten(p, q, d):
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = (dx * dx + dy * dy) ** 0.5
    return (p[0] + d * dx / n, p[1] + d * dy / n), (q[0] - d * dx / n, q[1] - d * dy / n)


@figure("d2-lbl-mapping", size=(FULL * 0.9, 2.05), alt=ALT)
def mapping(c):
    for i, j in F.items():
        if i == j:
            p = POS[i]
            c.arc((p[0] + 0.36, p[1]), 0.2, 215, 145, color="ink", width=style.VECTOR, arrow="->")
            continue
        p, q = shorten(POS[i], POS[j], R + 0.04)
        col = "ink" if i in CYCLIC else colour(i)
        c.arrow(p, q, color=col, width=style.VECTOR)
    for i, p in POS.items():
        col = colour(i)
        c.circle(p, R, color=col, width=style.VECTOR, fill=f"{col}!15")
        c.label(p, str(i), pos="center", size="footnotesize")
