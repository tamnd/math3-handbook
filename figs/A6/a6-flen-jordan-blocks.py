"""A6, Chapter 9, fig:flen-jordan-blocks. The matrix [[0, 1, 0], [0, 0, 0], [0, 0, 1]] as two Jordan blocks.

Left: the entries of A, with a box around the 2 by 2 block J_2(0) in the accent colour and a box around the 1 by 1
block J_1(1). Right: the action on the basis, e_2 -> e_1 -> 0 and e_3 -> e_3, with the summands k[x]/(x^2) and
k[x]/(x - 1). The program checks A e_2 = e_1, A e_1 = 0, A e_3 = e_3.
"""

from mhb.figlib import FULL, figure

A = [[0, 1, 0], [0, 0, 0], [0, 0, 1]]


def act(v):
    return [sum(A[i][j] * v[j] for j in range(3)) for i in range(3)]


E1, E2, E3 = [1, 0, 0], [0, 1, 0], [0, 0, 1]
assert act(E2) == E1 and act(E1) == [0, 0, 0] and act(E3) == E3

ALT = ("Left: the 3 by 3 matrix A with rows 0, 1, 0 and 0, 0, 0 and 0, 0, 1. A box in the accent colour holds the "
       "upper left 2 by 2 block J 2 of 0, and a box holds the lower right entry, the block J 1 of 1. Right: arrows "
       "e 2 to e 1 to 0, labelled k x mod x squared, and an arrow from e 3 to e 3, labelled k x mod x minus 1.")

S = 0.5


@figure("a6-flen-jordan-blocks", size=(FULL, 1.7), alt=ALT)
def jordan_blocks(c):
    for i, row in enumerate(A):
        for j, x in enumerate(row):
            c.label((S * j, -S * i), str(x), pos="center", size="footnotesize")
    c.label((-0.45, -S), "A =", pos="left", size="footnotesize")
    c.rounded_rect(-0.22, -S - 0.22, S + 0.22, 0.22, 0.06, color="accent", width=0.9)
    c.rounded_rect(2 * S - 0.2, -2 * S - 0.2, 2 * S + 0.2, -2 * S + 0.2, 0.06, color="ink", width=0.7)
    c.label((-0.25, 0.32), r"J_2(0)", pos="left", size="footnotesize", color="accent")
    c.label((2 * S + 0.25, -2 * S), r"J_1(1)", pos="right", size="footnotesize")
    x0 = 3.0
    xs = [x0, x0 + 1.3, x0 + 2.6]
    for x, t in zip(xs, ["e_2", "e_1", "0"]):
        c.label((x, 0), t, pos="center", size="footnotesize", color="accent")
    for a, b in zip(xs, xs[1:]):
        c.arrow((a + 0.25, 0), (b - 0.25, 0), color="accent", width=0.7)
    c.label((xs[1], 0.4), r"k[x]/(x^2)", pos="center", size="footnotesize", color="accent")
    c.label((x0, -1.0), "e_3", pos="center", size="footnotesize")
    c.arc((x0 + 0.42, -1.0), 0.2, 200, 160 + 360, color="ink", width=0.7, arrow="->")
    c.label((x0 + 1.0, -1.0), r"k[x]/(x - 1)", pos="right", size="footnotesize")
