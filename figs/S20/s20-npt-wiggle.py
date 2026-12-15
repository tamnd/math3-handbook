"""S20, Chapter 1, fig:npt-wiggle (04-npt-many-rules.md).

The sequences a_n = 2n and b_n = 2n + (n - 1)(n - 2)(n - 3). The added product is 0 for n = 1, 2, 3, so the two
sequences start 2, 4, 6. For n = 4 the product is 6, and b_4 = 14 while a_4 = 8.
"""
from mhb.figlib import FULL, figure

A = [(n, 2 * n) for n in range(1, 6)]
B = [(n, 2 * n + (n - 1) * (n - 2) * (n - 3)) for n in range(1, 6)]
assert [v for _, v in A] == [2, 4, 6, 8, 10]
assert [v for _, v in B] == [2, 4, 6, 14, 34]


@figure("s20-npt-wiggle", size=(FULL * 0.55, 2.5), aspect="auto", alt="Axes with n from 1 to 5. The dots of 2n are at heights 2, 4, 6, 8, 10 on a line. The dots of the second sequence are the same for n = 1, 2, 3, and then jump to 14 and 34.")
def wiggle(c):
    c.axes(0, 5.6, 0, 36, xlabel="n", ylabel="", xticks=list(range(1, 6)), yticks=[10, 20, 30])
    c.points(A[3:], color="series1", r=2.4)
    c.points(B[3:], color="series2", r=2.4)
    c.points(A[:3], color="ink", r=2.4)
    c.label(A[-1], "2n", pos="below", color="series1", size="footnotesize")
    c.label(B[-1], "2n + (n-1)(n-2)(n-3)", pos="left", color="series2", size="footnotesize")
