"""S17, Chapter 5, fig:fcomp-arrows (01-fcomp-row.md).

Three columns 1..4: arrows of f from the first column to the second, arrows of g from the second to the third.
f: 1->2, 2->3, 3->3, 4->1; g: 1->4, 2->1, 3->2, 4->4; so g o f: 1->1, 2->2, 3->2, 4->4.
"""
from mhb.figlib import WIDE, figure

F = {1: 2, 2: 3, 3: 3, 4: 1}
G = {1: 4, 2: 1, 3: 2, 4: 4}
assert {x: G[F[x]] for x in F} == {1: 1, 2: 2, 3: 2, 4: 4}
assert {x: F[G[x]] for x in G} == {1: 1, 2: 2, 3: 3, 4: 1}


def y(n):
    return 5 - n


@figure("s17-fcomp-arrows", size=(WIDE, 2.2), aspect="auto", alt="Three columns of the numbers 1 to 4. Solid arrows labelled f go from the left column to the middle column: 1 to 2, 2 to 3, 3 to 3 and 4 to 1. Dashed arrows labelled g go from the middle column to the right column: 1 to 4, 2 to 1, 3 to 2 and 4 to 4.")
def arrows(a):
    for col in (0, 5, 10):
        a.rounded_rect(col - 0.8, 0.3, col + 0.8, 4.7, 0.4, color="muted")
        for n in range(1, 5):
            a.text((col, y(n)), str(n))
    for x, v in F.items():
        a.arrow((0.5, y(x)), (4.5, y(v)), color="ink")
    for u, v in G.items():
        a.arrow((5.5, y(u)), (9.5, y(v)), color="accent", dash="dashed")
    a.label((2.5, 5.2), "f", pos="center")
    a.label((7.5, 5.2), "g", pos="center", color="accent")
