"""G7, Chapter 1, fig:avar-product. The diagonal of the plane is not closed in the product topology.

A basic open set of the product topology leaves out finitely many vertical lines x = a and horizontal lines y = b. The
program takes three of each, checks that p = (1, -1) lies in the set, and counts the points of the diagonal that are left
out: one for each different number among the a and b.
"""

from mhb.figlib import FULL, figure

A = [-1.5, -0.3, 1.7]
B = [-1.7, 0.4, 1.2]
P = (1.0, -1.0)
assert P[0] != P[1] and P[0] not in A and P[1] not in B
OUT = sorted(set(A) | set(B))
assert len(OUT) == 6

ALT = ("Two panels. Left: the plane with the diagonal line x = y and a point p below it. Right: the same plane with three "
       "dashed vertical lines and three dashed horizontal lines that miss p. They meet the diagonal in six open dots, "
       "and the rest of the diagonal lies outside the dashed lines.")
R = 2.1


@figure("g7-avar-product", size=(FULL, 2.2), panels=2, alt=ALT)
def product(a, b):
    for c in (a, b):
        c.path([(-R, -R), (R, -R), (R, R), (-R, R)], color="light", width=0.5, closed=True)
        c.curve([(-R, -R), (R, R)], color="accent")
    for x in A:
        b.segment((x, -R), (x, R), color="ink", width=0.6, dash="dashed")
    for y in B:
        b.segment((-R, y), (R, y), color="ink", width=0.6, dash="dashed")
    for t in OUT:
        b.point((t, t), color="accent", hollow=True, r=2.0)
    for c in (a, b):
        c.point(P, "p", pos="right", color="ink", size="footnotesize")
    a.label((0.4, 0.4), "x = y", pos="above left", size="footnotesize")
    a.label((0, -R), "x", pos="below", size="footnotesize")
    a.label((-R, 0), "y", pos="left", size="footnotesize")
    b.label((A[0], -R), "a_1", pos="below", size="footnotesize")
    b.label((A[1], -R), "a_2", pos="below", size="footnotesize")
    b.label((A[2], -R), "a_3", pos="below", size="footnotesize")
    for i, y in enumerate(B):
        b.label((R, y), "b_%d" % (i + 1), pos="right", size="footnotesize")
