"""N24, Chapter 4, fig:abeq-triangle. The two orders of integration over the triangle 0 <= s <= t <= x.

The left side of the equation at t is an integral over the vertical segment at t. After the second integration over t
from 0 to x, a fixed s belongs to the points t from s to x, a horizontal segment.
"""

from mhb.figlib import FULL, figure

X, T, S = 1.0, 0.66, 0.3
assert 0 < S < T < X

ALT = ("The triangle under the diagonal s = t for t from 0 to x. A vertical segment at t goes from the axis up to the "
       "diagonal. A horizontal segment at the height s goes from the diagonal, where t = s, to the right side, where "
       "t = x.")


@figure("n24-abeq-triangle", size=(FULL * 0.62, 2.5), alt=ALT)
def triangle(c):
    c.axes(0, 1.12, 0, 1.12, xlabel="t", ylabel="s", xticks=[S, T, X], xticklabels=["s", "t", "x"], yticks=[S],
           yticklabels=["s"], over=0.06)
    c.region([(0, 0), (X, 0), (X, X)], color="series1", k=0.88)
    c.segment((0, 0), (X, X), color="series1", width=1.0)
    c.segment((X, 0), (X, X), color="series1", width=1.0)
    c.helper((0, S), (S, S))
    c.helper((S, 0), (S, S))
    c.segment((T, 0), (T, T), color="series2", width=2.0)
    c.segment((S, S), (X, S), color="series3", width=2.0)
    c.label((0.5, 0.5), "s = t", pos="above left", size="scriptsize", color="series1", gap=3)
