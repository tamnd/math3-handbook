"""N12, Chapter 2, fig:sadj-graph. The graph of A, its image under J, and the graph of A*.

Left: A x = x / 2 on R. J(x, y) = (-y, x) turns the graph by a right angle, and the orthogonal complement of the
turned graph is the graph of A*, which is the graph of A again. The program checks that J is a rotation by 90
degrees, that the direction of J Gamma(A) is orthogonal to the graph of A, and that A* = A, by
<y, A x> = <A y, x>. Right: points (x_n, A x_n) with x_n -> 0 and A x_n -> z = 1, so the closure of the graph
contains (0, 1) and is not a graph.
"""

import math

from mhb.figlib import figure

SLOPE = 0.5


def J(p):
    return (-p[1], p[0])


g = (1.0, SLOPE)
jg = J(g)
assert abs(g[0] * jg[0] + g[1] * jg[1]) < 1e-12
assert abs(math.hypot(*jg) - math.hypot(*g)) < 1e-12
# the complement of J Gamma(A) is spanned by g, so Gamma(A*) = Gamma(A)
assert all(abs(y * SLOPE * x - SLOPE * y * x) < 1e-12 for x in (1.0, -2.0) for y in (0.5, 3.0))
PTS = [(1 / n, 1 - 0.6 / n) for n in range(1, 9)]
assert PTS[-1][0] < 0.13 and abs(PTS[-1][1] - 1) < 0.1

ALT = ("Two panels. Left: in the plane, the line y = x/2, which is the graph of A and also of A*, and the line "
       "y = -2x, which is its image under J, the graph turned by a right angle; a right angle mark sits at the origin. "
       "Right: dots (x_n, A x_n) that move left towards the point (0, z) on the vertical axis, marked by an open "
       "circle; the closure of the graph contains it, so it is not a graph.")


@figure("n12-sadj-graph", size=(4.6, 2.2), panels=2, share=False, alt=ALT)
def graph(left, right):
    left.axes(-1.6, 1.6, -1.6, 1.6, xlabel="x", ylabel="y", xticks=(), yticks=(), over=0.25, zero="")
    left.curve([(-1.6, -0.8), (1.6, 0.8)], color="accent")
    left.curve([(-0.8, 1.6), (0.8, -1.6)], color="muted", dash="dashed", width=0.9)
    left.right_angle((0, 0), (1, 0.5), (-0.5, 1))
    left.label((1.6, 0.8), r"\Gamma(A) = \Gamma(A^*)", pos="above left", size="scriptsize", color="accent", gap=3)
    left.label((-0.75, 1.5), r"J \Gamma(A)", pos="left", size="scriptsize", gap=3)
    right.axes(-0.2, 1.2, -0.2, 1.4, xlabel="x", ylabel="y", xticks=(), yticks=(), over=0.2, zero="")
    for p in PTS:
        right.point(p, color="accent", r=1.4)
    right.point((0, 1), color="accent", hollow=True, r=2.0)
    right.label((0, 1), r"(0, z)", pos="left", size="scriptsize", gap=4)
    right.label(PTS[0], r"(x_n, A x_n)", pos="below", size="scriptsize", color="accent", gap=4)
