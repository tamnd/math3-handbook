"""N3, Chapter 12, fig:bv-distribution.

The distribution function F of the mixed distribution: X = 0 with probability 1/2, and otherwise X is uniform on
[0, 1]. So F = 0 on [-1, 0), F(x) = (1 + x)/2 on [0, 1) and F = 1 on [1, 2]. It jumps by 1/2 at 0; the filled dot
at (0, 1/2) shows that F is continuous from the right, and the hollow dot marks the left limit 0.

The method: the program checks the values of F, and checks E X = 1/4 and E X^2 = 1/6 with Riemann-Stieltjes sums
over a fine partition of [-1, 1].
"""

from mhb.figlib import FULL, figure


def F(x):
    if x < 0:
        return 0.0
    if x < 1:
        return (1 + x) / 2
    return 1.0


assert F(-1e-9) == 0 and F(0) == 0.5 and F(1) == 1
N = 20000
XS = [-1 + 2 * i / N for i in range(N + 1)]
for p, exact in ((1, 0.25), (2, 1 / 6)):
    s = sum(((XS[i] + XS[i + 1]) / 2) ** p * (F(XS[i + 1]) - F(XS[i])) for i in range(N))
    assert abs(s - exact) < 1e-3
ALT = ("A graph on [-1, 2]: zero up to x = 0, a jump to 1/2 at 0 with a filled dot on top and a hollow dot below, "
       "then a straight rise to 1 at x = 1, and then constant 1.")


@figure("n3-bv-distribution", size=(FULL * 0.7, 2.0), aspect="auto", alt=ALT)
def distribution(a):
    a.axes(-1.1, 2.15, 0, 1.2, xlabel="x", ylabel="", xticks=[-1, 1, 2], yticks=[0.5, 1])
    a.segment((-1, 0), (0, 0), color="series1", width=1.2)
    a.segment((0, 0.5), (1, 1), color="series1", width=1.2)
    a.segment((1, 1), (2, 1), color="series1", width=1.2)
    a.point((0, 0), r=1.4, hollow=True, color="series1")
    a.point((0, 0.5), r=1.4, color="series1")
    a.label((2, 1), r"F", pos="above", size="footnotesize", color="series1")
