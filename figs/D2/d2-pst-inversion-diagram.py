"""D2, Chapter 3, fig:pst-inversion-diagram. Two pictures of the 6 inversions of w = 35142.

Left: the plot of w, a dot at (i, w_i) for each place i. Each inversion, a pair i < j with w_i > w_j, is a segment
that falls from left to right. Right: the strings of w, from the place i in the top row to the value w_i in the
bottom row; two strings cross exactly when their pair is an inversion. The method: the program lists the pairs with
w_i > w_j, checks that there are 6 of them, and checks that the strings of a pair cross (the order at the top and
at the bottom differ) exactly for these pairs.
"""

from mhb.figlib import FULL, figure, style

W = [3, 5, 1, 4, 2]
N = len(W)
INV = [(i, j) for i in range(N) for j in range(i + 1, N) if W[i] > W[j]]
assert len(INV) == 6
assert all(((i < j) != (W[i] < W[j])) == ((i, j) in INV) for i in range(N) for j in range(i + 1, N))

ALT = ("Left: five dots in a square grid at the points (1, 3), (2, 5), (3, 1), (4, 4), (5, 2), with six segments "
       "that fall to the right, one for each inversion. Right: five strings from the numbers 1 to 5 in a top row to "
       "the numbers 3, 5, 1, 4, 2 in a bottom row; they cross at six points.")


@figure("d2-pst-inversion-diagram", size=(FULL, 2.0), alt=ALT)
def diagram(c):
    c.grid(0.5, N + 0.5, 0.5, N + 0.5, step=1.0, color="light")
    for i, j in INV:
        c.segment((i + 1, W[i]), (j + 1, W[j]), color="accent", width=style.VECTOR)
    for i in range(N):
        c.point((i + 1, W[i]), r=2.4)
        c.label((i + 1, 0.5), str(i + 1), pos="below", size="footnotesize", color="muted")
        c.label((0.5, i + 1), str(i + 1), pos="left", size="footnotesize", color="muted")
    c.text((3, 0.0), "place $i$", pos="below", size="footnotesize")
    c.text((-0.1, 3), "value $w_i$", pos="left", size="footnotesize")
    x0, top, bot = 8.0, 5.0, 1.0
    for i in range(N):
        c.segment((x0 + i, top), (x0 + W[i] - 1, bot), color="accent", width=style.CURVE)
        c.label((x0 + i, top), str(i + 1), pos="above", size="footnotesize")
        c.label((x0 + W[i] - 1, bot), str(W[i]), pos="below", size="footnotesize")
        c.point((x0 + i, top), r=1.5)
        c.point((x0 + W[i] - 1, bot), r=1.5)
    c.text((x0 - 0.9, top), "place", pos="left", size="footnotesize")
    c.text((x0 - 0.9, bot), "value", pos="left", size="footnotesize")
