"""N12, Chapter 1, fig:ubd-graph. The graph of A e_k = k e_k on l^2, cut by the plane of the k-th coordinates of x
and of A x: the line y = k x, for k = 1, 2, 4, 8.

The program checks that the angle of the line y = k x with the vertical axis is arctan(1/k), which falls to 0 as k
grows. The lines meet the vertical axis only at the origin, since y = k x is 0 there.
"""

import math

from mhb.figlib import figure

KS = (1, 2, 4, 8)
L = 1.4   # the half-width of the window
ANGLE = {k: math.degrees(math.atan(1 / k)) for k in KS}
assert [round(ANGLE[k], 2) for k in KS] == [45.0, 26.57, 14.04, 7.13]
assert all(ANGLE[a] > ANGLE[b] for a, b in zip(KS, KS[1:]))


def end(k):
    return min(L, L / k)


ALT = ("Two axes, the k-th coordinate of x across and the k-th coordinate of A x up; the vertical axis is the "
       "subspace {0} + H. Four lines through the origin with slopes 1, 2, 4 and 8, labeled k = 1, 2, 4, 8. As k "
       "grows the lines turn toward the vertical axis, but each line crosses it only at the origin.")


@figure("n12-ubd-graph", size=(3.0, 2.6), alt=ALT)
def graph(c):
    c.axes(-L, L, -L, L, xlabel="x_k", ylabel=r"(Ax)_k", xticks=(), yticks=(), over=0.15, zero="")
    # the labels alternate between the upper and the lower ends of the lines, so that they do not meet
    where = {1: (1, "right"), 2: (-1, "below left"), 4: (1, "above right"), 8: (-1, "below right")}
    for i, k in enumerate(KS):
        e = end(k)
        col = f"series{i + 1}"
        c.segment((-e, -k * e), (e, k * e), color=col, width=0.9)
        sgn, pos = where[k]
        c.label((sgn * e, sgn * k * e), f"k = {k}", pos=pos, size="scriptsize", color=col, gap=2)
    c.label((0, 0.9), r"\{0\} \oplus \mathcal{H}", pos="left", size="scriptsize", color="muted", gap=3)
