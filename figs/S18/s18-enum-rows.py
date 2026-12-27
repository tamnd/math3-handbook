"""S18, Chapter 6, fig:enum-rows (02-enum-limit.md).

The points (n, a_n) and (n, b_n) for n = 1..20 around the dashed line y = e.
"""
import math

from mhb.figlib import FULL, figure

A = [(n, (1 + 1 / n) ** n) for n in range(1, 21)]
B = [(n, (1 + 1 / n) ** (n + 1)) for n in range(1, 21)]
assert all(p[1] < math.e < q[1] for p, q in zip(A, B))
assert all(A[i][1] < A[i + 1][1] and B[i][1] > B[i + 1][1] for i in range(19))


@figure("s18-enum-rows", size=(FULL * 0.85, 2.3), aspect="auto", alt="Twenty points of a lower row that rise from 2 to about 2.65, and twenty points of an upper row that fall from 4 to about 2.79. A dashed horizontal line at e lies between the two rows.")
def fig(c):
    c.axes(0, 20.8, 1.9, 4.1, xlabel=r"n", ylabel="", origin=(0, 1.9), zero="", xticks=[5, 10, 15, 20],
           yticks=[2, 2.5, 3, 3.5, 4])
    c.segment((0, math.e), (20.8, math.e), color="muted", dash="dashed")
    c.label((20.8, math.e), r"e", pos="right", color="muted")
    c.points(A, color="series1", r=1.4)
    c.points(B, color="series2", r=1.4)
    c.label((3, A[2][1]), r"a_n", pos="below right", color="series1", size="footnotesize")
    c.label((3, B[2][1]), r"b_n", pos="above right", color="series2", size="footnotesize")
