"""N10, Chapter 8, fig:symb-markov. A Markov partition of the tent map T(x) = 1 - |2x - 1| and its graph.

The points 0, 1/2, 2/3 and 1 cut [0, 1] into J_1 = [0, 1/2], J_2 = [1/2, 2/3] and J_3 = [2/3, 1]. T maps the set of
these points into itself, so the image of each J_i is a union of the J_j: T(J_1) = J_1 u J_2 u J_3, T(J_2) = J_3
and T(J_3) = J_1 u J_2. (a) The graph of T with the partition on both axes. (b) The graph of the transition
matrix M. The program checks the images, that the lengths (1/2, 1/6, 1/3) form an eigenvector of M for the
eigenvalue 2, and that tr M^n = 2^n + (-1)^n for n <= 12.
"""

from fractions import Fraction as Q

from n10symb import draw_digraph, trace

from mhb.figlib import FULL, figure, style

CUTS = [Q(0), Q(1, 2), Q(2, 3), Q(1)]
J = list(zip(CUTS, CUTS[1:]))


def tent(x):
    return 2 * x if x <= Q(1, 2) else 2 - 2 * x


def image(lo, hi):
    pts = [tent(lo), tent(hi)] + ([Q(1)] if lo < Q(1, 2) < hi else [])
    return min(pts), max(pts)


assert all(tent(x) in CUTS for x in CUTS)
M = [[int(image(*a)[0] <= b[0] and b[1] <= image(*a)[1]) for b in J] for a in J]
assert M == [[1, 1, 1], [0, 0, 1], [1, 1, 0]]
L = [b - a for a, b in J]
assert [sum(M[i][j] * L[j] for j in range(3)) for i in range(3)] == [2 * x for x in L]
assert all(trace(M, n) == 2 ** n + (-1) ** n for n in range(1, 13))
EDGES = [(0, 0, 200), (0, 1, 0.18), (0, 2, 0.28), (1, 2, 0.18), (2, 0, 0.18), (2, 1, 0.18)]
assert {(i, j) for i, j, _ in EDGES} == {(i, j) for i in range(3) for j in range(3) if M[i][j]}

ALT = ("Two panels. Left: the graph of the tent map in the unit square, with dashed lines at 1/2 and 2/3 on both "
       "axes cutting the square into a grid of nine boxes; the three intervals of the horizontal axis are "
       "labelled J1, J2, J3. Right: a directed graph on three circles 1, 2, 3, with a loop at 1, arrows from 1 to "
       "2 and 3, from 2 to 3, and from 3 to 1 and 2.")


@figure("n10-symb-markov", size=(FULL, 2.3), panels=2, share=False, ratios=(1, 1.1), alt=ALT)
def markov(a, b):
    a.view(-0.14, 1.12, -0.16, 1.1)
    a.axes(0, 1, 0, 1, xlabel="x", ylabel="", xticks=[0.5, 2 / 3, 1], yticks=[0.5, 2 / 3, 1],
           xticklabels=["", "", ""], yticklabels=["\\tfrac12", "\\tfrac23", "1"], over=0.06)
    for t in (0.5, 2 / 3, 1):
        a.path([(t, 0), (t, 1)], color="muted", width=style.CTRL, dash="dashed")
        a.path([(0, t), (1, t)], color="muted", width=style.CTRL, dash="dashed")
    a.path([(0, 0), (0.5, 1), (1, 0)], color="ink", width=style.CURVE)
    for k, (lo, hi) in enumerate(J):
        a.label(((float(lo) + float(hi)) / 2, 0), f"J_{k + 1}", pos="below", size="footnotesize")
    b.view(-1.0, 2.0, -0.6, 1.75)
    draw_digraph(b, [(0, 0), (1.4, 0), (0.7, 1.2)], EDGES, labels=["1", "2", "3"])
