"""C17, Chapter 4, fig:frdl-no-multiplier. Constraints that close up to 0, and dual values that never reach 0.

Minimize -x over x in R with x/n - 1/n^2 <= 0 for n = 1, 2, ..., a constraint in the cone of nonnegative
sequences in l^2. (a) The half-line x <= 1/n for n = 1, ..., 8, one row each; their intersection is x <= 0, so the
value is 0. (b) The dual value of y = N e_N is -1/N, and no y has the dual value 0. The program checks the dual
value of N e_N against the formula -sum y_n/n^2 with sum y_n/n = 1.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

ROWS = 8
NS = range(1, 11)
for n in NS:
    y = {n: Fraction(n)}
    assert sum(c / k for k, c in y.items()) == 1
    assert -sum(c / k ** 2 for k, c in y.items()) == Fraction(-1, n)

ALT = ("Two panels. (a) Eight horizontal half-lines, one per row, that end on the right at 1, 1/2, 1/3 and so on, "
       "and a dashed vertical line at 0 where these ends pile up. (b) Ten dots at heights -1, -1/2, -1/3 and so on "
       "below a dashed line at height 0, which they approach and never reach.")


@figure("c17-frdl-no-multiplier", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def no_multiplier(a, b):
    a.view(-1.25, 1.35, -0.2, ROWS + 1.3)
    a.axes(-1.0, 1.1, 0, ROWS + 0.6, xlabel="x", ylabel="n", xticks=[0, 1], yticks=[1, 4, 8], origin=(-1.0, 0.0),
           over=0.2)
    for n in range(1, ROWS + 1):
        a.segment((-0.92, n), (1 / n, n), color="accent", width=1.0)
        a.point((1 / n, n), r=1.3, color="accent")
    a.segment((0.0, 0.0), (0.0, ROWS + 0.6), color="ink", width=0.6, dash="dashed")
    a.caption = r"$x \le \frac1n$ for each $n$ leaves $x \le 0$"
    b.view(-0.6, 11.4, -1.3, 0.45)
    b.axes(0, 11, -1.15, 0.2, xlabel="N", ylabel="", xticks=[1, 5, 10], yticks=[-1, 0], origin=(0.0, -1.15), over=0.1)
    for n in NS:
        b.point((n, -1 / n), r=1.4, color="accent")
    b.segment((0.0, 0.0), (11.0, 0.0), color="ink", width=0.6, dash="dashed")
    b.caption = r"the dual value $-\frac1N$ of $y = N e_N$"
