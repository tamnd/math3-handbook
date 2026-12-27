"""C7, Chapter 8, fig:mati-packing. Two copies of K_4 joined by two edges: two spanning trees and the partition against three.

The program checks that the 14 edges are two disjoint spanning trees, and that two edges run between the boxes."""

from mhb.figlib import FULL, figure

AT = {1: (0, 1.6), 2: (1.9, 1.6), 3: (1.9, 0), 4: (0, 0), 5: (3.6, 1.6), 6: (5.5, 1.6), 7: (5.5, 0), 8: (3.6, 0)}
SOLID = [(1, 2), (2, 3), (3, 4), (2, 5), (5, 6), (6, 7), (7, 8)]
DASHED = [(1, 3), (1, 4), (2, 4), (3, 8), (5, 7), (5, 8), (6, 8)]


def tree(edges):
    at = {v: v for v in AT}
    for p, q in edges:
        if at[p] == at[q]:
            return False
        a, b = at[p], at[q]
        at = {v: b if x == a else x for v, x in at.items()}
    return len(set(at.values())) == 1


assert tree(SOLID) and tree(DASHED) and len(set(SOLID) | set(DASHED)) == 14
assert sum((p <= 4) != (q <= 4) for p, q in SOLID + DASHED) == 2 < 3
assert all((p, q) in SOLID + DASHED for k in (0, 4) for p in range(k + 1, k + 5) for q in range(p + 1, k + 5))

ALT = ("Eight vertices in two boxes. The box on the left has the vertices 1 to 4 and all six edges between them, and the box on the right has "
       "5 to 8 and all six edges. The edges 25 and 38 join the boxes. The solid edges are the path 4, 3, 2, 1 with 25 and the path 5, 6, 7, "
       "8. The dashed edges are 13, 14, 24, 38, 57, 58, 68.")


@figure("c7-mati-packing", size=(FULL * 0.8, 2.1), alt=ALT)
def packing(c):
    c.view(-0.6, 6.1, -0.6, 2.2)
    for x in (0, 3.6):
        c.rounded_rect(x - 0.42, -0.42, x + 2.32, 2.02, 0.3, color="muted", fill="light", width=0.8)
    for p, q in SOLID:
        c.segment(AT[p], AT[q], color="ink", width=1.9)
    for p, q in DASHED:
        c.segment(AT[p], AT[q], color="accent", width=1.6, dash="dashed")
    for v, p in AT.items():
        c.circle(p, 0.2, color="ink", fill="white", width=0.8)
        c.label(p, str(v), pos="center", size="footnotesize")
