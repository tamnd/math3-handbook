"""F6, Chapter 12, fig:shv-opening. Functions that agree on overlaps glue, and a bound that holds on each piece of a
cover need not hold on the union.

(a) The function f(x) = x^2 on (-2, 1), and the function g on (-1, 2) with g(x) = x^2 for x < 1 and g(x) = 2x - 1 for
x ≥ 1. They agree on the overlap (-1, 1), so they glue to one continuous function on (-2, 2). (b) The restrictions of
the function x to the intervals (n - 1, n + 1) for n ∈ ℤ, drawn for |n| ≤ 2. Each restriction is bounded by |n| + 1,
and two of them agree where both are defined, but the function x that they glue to is not bounded on ℝ.
"""

from mhb.figlib import FULL, figure


def f(x):
    return x * x


def g(x):
    return x * x if x < 1 else 2 * x - 1


GRID = [i / 1000 for i in range(-2999, 3000)]
assert all(f(x) == g(x) for x in GRID if -1 < x < 1)              # f = g on the overlap (-1, 1)
assert abs(g(1 - 1e-9) - g(1)) < 1e-8                               # g is continuous at 1
glued = [(f(x) if x < 1 else g(x)) for x in GRID if -2 < x < 2]
assert len(glued) == 3999
for n in range(-2, 3):
    piece = [x for x in GRID if n - 1 < x < n + 1]
    assert max(abs(x) for x in piece) < abs(n) + 1                  # bounded by |n| + 1 on (n - 1, n + 1)
    assert max(abs(x) for x in piece) > abs(n) + 1 - 0.01           # and by nothing smaller
assert max(abs(x) for x in GRID) > 2.99                             # the glued function x is not bounded

ALT = ("Left: the graph of x squared from minus 2 to 1 in one colour and the graph of g from minus 1 to 2 in another, "
       "with two bars under the axis for the two intervals. The graphs coincide between minus 1 and 1, where g "
       "turns into a straight line at 1. Right: the line y equals x, and five overlapping bars under the axis for "
       "the intervals from n minus 1 to n plus 1.")


@figure("f6-shv-opening", size=(FULL, 2.0), panels=2, alt=ALT)
def opening(a, b):
    a.axes(-2.4, 2.7, -2.0, 4.4, xticks=[-2, -1, 1, 2], yticks=[1, 2, 3])
    a.function(f, -2.0, 1.0, color="series1", width=2.2)
    a.function(g, -1.0, 2.0, color="series2")
    a.segment((-2.0, -1.1), (1.0, -1.1), color="series1", width=2.0)
    a.segment((-1.0, -1.5), (2.0, -1.5), color="series2", width=2.0)
    a.label((-1.6, 2.56), "f", pos="left", color="series1")
    a.label((1.8, 2.6), "g", pos="right", color="series2")
    a.caption = r"$f$ and $g$ glue"
    b.axes(-3.3, 3.3, -3.3, 3.3, xticks=[-2, 2], yticks=[-2, 2], zero="")
    b.function(lambda x: x, -3.0, 3.0, color="ink")
    for n in range(-2, 3):
        y = -3.9 - 0.3 * (n % 2)
        b.segment((n - 1, y), (n + 1, y), color="series1" if n % 2 else "series2", width=2.0)
    b.caption = r"bounded pieces of $x$"
