"""F10, Chapter 5, fig:etop-graph-of-function. The graph of a function as a relation in the grid A x B.

A = {1, 2, 3}, B = {1, 2} and f(1) = 2, f(2) = 1, f(3) = 2. The program checks that the marked set has exactly one
point in each column, and it counts the relations R in A x B, 64 of them, and those with one point in each column,
8 of them.
"""

from itertools import product

from mhb.figlib import FULL, figure

A, B = [1, 2, 3], [1, 2]
F = {1: 2, 2: 1, 3: 2}
GRAPH = {(a, F[a]) for a in A}
GRID = [(a, b) for a in A for b in B]
assert all(sum(1 for b in B if (a, b) in GRAPH) == 1 for a in A)
N_REL, N_FUN = 0, 0
for bits in product((0, 1), repeat=len(GRID)):
    R = {p for p, k in zip(GRID, bits) if k}
    N_REL += 1
    N_FUN += all(sum(1 for b in B if (a, b) in R) == 1 for a in A)
assert (N_REL, N_FUN) == (64, 8)

ALT = ("A grid of six positions with three columns labeled 1, 2, 3 for A and two rows labeled 1, 2 for B. Filled "
       "colored dots mark the points (1, 2), (2, 1) and (3, 2), one in each column; the other three positions are "
       "hollow dots.")


@figure("f10-etop-graph-of-function", size=(FULL * 0.5, 1.5), alt=ALT)
def graph(c):
    c.view(0.2, 3.8, 0.2, 2.6)
    for a, b in GRID:
        if (a, b) in GRAPH:
            c.point((a, b), color="accent", r=3.0)
        else:
            c.point((a, b), color="muted", hollow=True, r=2.4)
    for a in A:
        c.label((a, 0.45), str(a), pos="center", size="footnotesize")
    for b in B:
        c.label((0.45, b), str(b), pos="center", size="footnotesize")
    c.label((3.55, 0.45), "A", pos="center")
    c.label((0.45, 2.45), "B", pos="center")
