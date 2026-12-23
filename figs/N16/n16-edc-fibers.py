"""N16, Chapter 10, fig:edc-fibers. The measure with the density x + y on the square and five conditional measures.

The lines are x = 0.1, 0.3, 0.5, 0.7, 0.9. The program asserts that each density (x + t)/(x + 1/2) has the integral
1, that x + 1/2 times it is x + t, and that all five are 1 at t = 1/2.
"""

from mhb.figlib import FULL, figure, tint

XS = [0.1, 0.3, 0.5, 0.7, 0.9]
N = 16


def density(x, t):
    return (x + t) / (x + 0.5)


for x in XS:
    assert abs(sum(density(x, (j + 0.5) / 100) for j in range(100)) / 100 - 1) < 1e-12
    assert abs(density(x, 0.5) - 1) < 1e-12
    assert all(abs((x + 0.5) * density(x, j / 10) - (x + j / 10)) < 1e-12 for j in range(11))

ALT = ("Left, a unit square that is light at the lower left corner and dark at the upper right corner, with five "
       "vertical lines. Right, five straight lines that rise and all cross at the point (1/2, 1). The line of x = "
       "0.1 is the steepest, and the line of x = 0.9 is the flattest.")


@figure("n16-edc-fibers", size=(FULL * 0.95, 2.5), panels=2, share=False, aspect="auto", ratios=(1.0, 1.25), alt=ALT)
def fibers(left, right):
    for i in range(N):
        for j in range(N):
            a, b, h = i / N, j / N, 1 / N
            left.polygon([(a, b), (a + h, b), (a + h, b + h), (a, b + h)],
                         fill=tint("ink", 1 - 0.32 * (a + b + h)), color=None)
    left.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.5)
    for x in XS:
        left.segment((x, 0), (x, 1), color="accent", width=1.1)
        left.label((x, 0), f"{x}", pos="below", size="footnotesize", gap=4)
    left.label((0, 0.5), "y", pos="left", size="footnotesize", gap=4)
    left.label((1, 0), "x", pos="below right", size="footnotesize", gap=5)
    right.axes(0, 1.12, 0, 2.0, xlabel="y", ylabel="", xticks=[0.5, 1], xticklabels=["0.5", "1"], yticks=[1, 2],
               yticklabels=["1", "2"], zero="0", over=0.0)
    for x in XS:
        right.segment((0, density(x, 0)), (1, density(x, 1)), color="accent", width=0.9)
    right.label((1, density(0.1, 1)), "x = 0.1", pos="right", size="footnotesize", gap=4)
    right.label((1, density(0.9, 1)), "x = 0.9", pos="right", size="footnotesize", gap=4)
