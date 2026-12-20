"""N7, Chapter 4, fig:hahn-one-step. The interval of the allowed values in one step of the extension.

On the plane, M is the first axis, f(t, 0) = t and x_0 = (0, 1). The value c = F(x_0) is allowed when
t - p(t, -1) <= c <= p(t, 1) - t for all t. For p = ||.||_1 the lower curve has the supremum -1 and the upper curve the
infimum 1, so the interval is [-1, 1]. For p = ||.||_2 both bounds are 0 and the interval is {0}; neither bound is
attained. The program checks these bounds on a fine grid and far out.
"""

import math

from mhb.figlib import FULL, figure


def p1(x, y):
    return abs(x) + abs(y)


def p2(x, y):
    return math.hypot(x, y)


def upper(p):
    return lambda t: p(t, 1) - t


def lower(p):
    return lambda t: t - p(t, -1)


GRID = [i / 100 for i in range(-1000, 1001)]
assert abs(min(upper(p1)(t) for t in GRID) - 1) < 1e-12 and abs(max(lower(p1)(t) for t in GRID) + 1) < 1e-12
assert min(upper(p2)(t) for t in GRID) > 0 and max(lower(p2)(t) for t in GRID) < 0
assert upper(p2)(1e6) < 1e-6 and lower(p2)(1e6) > -1e-6
assert all(lower(p)(t) <= upper(p)(s) for p in (p1, p2) for t in GRID[::50] for s in GRID[::50])

ALT = ("Two panels with the t axis across. In each, a falling curve on top, the upper bound p(t, 1) - t, and a rising "
       "curve below, the lower bound t - p(t, -1). Left, for the norm with index 1, the top curve comes down to the "
       "level 1 and stays there for t > 0, the bottom curve rises to -1 for t > 0, and a shaded band between -1 and 1 "
       "marks the allowed values. Right, for the Euclidean norm, both curves tend to 0 as t grows, and only the "
       "value 0 is allowed, marked by a line.")

T0, T1 = -2, 3


def panel(c, p, lo, hi, caption):
    c.axes(T0, T1, -3, 3, xlabel="t", ylabel="", xticks=[], yticks=[-1, 1], origin=(T0, 0), zero="",
           over=0.3)
    c.path([(0, -3), (0, 3)], color="muted", width=0.4)
    if hi > lo:
        c.region([(T0, lo), (T1, lo), (T1, hi), (T0, hi)], color="series3", k=0.8)
    else:
        c.segment((T0, lo), (T1, lo), color="series3", width=1.2)
    c.function(upper(p), T0, T1, n=300, color="series1", width=1.1, ymax=3)
    c.function(lower(p), T0, T1, n=300, color="series2", width=1.1, ymax=3)
    c.label((2.2, upper(p)(2.2)), "p(t, 1) - t", pos="above", size="scriptsize", color="series1", gap=3)
    c.label((2.2, lower(p)(2.2)), "t - p(t, -1)", pos="below", size="scriptsize", color="series2", gap=3)
    c.caption = caption


@figure("n7-hahn-one-step", size=(FULL, 2.2), panels=2, share=True, aspect="auto", alt=ALT)
def one_step(a, b):
    panel(a, p1, -1, 1, r"$p = \lVert \cdot \rVert_1$: $c \in [-1, 1]$")
    panel(b, p2, 0, 0, r"$p = \lVert \cdot \rVert_2$: $c = 0$")
