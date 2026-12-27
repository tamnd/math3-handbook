"""N24, Chapter 7, fig:siec-ends. Solutions of T phi = 1 and of T phi = x with a different behavior at the ends.

The program checks each solution: the principal value of phi(t)/(t - x) over pi is the right side.
"""

import math

from mhb.figlib import FULL, figure


def root(x):
    return math.sqrt(1 - x * x)


def right_end(x):
    return -math.sqrt((1 - x) / (1 + x))


def left_end(x):
    return math.sqrt((1 + x) / (1 - x))


def neither(x):
    return (x + 0.35) / root(x)


def both(x):
    return -root(x)


def shifted(x):
    return -root(x) + 0.5 / root(x)


def transform(g, k, n=96):
    x = math.cos(math.pi * k / n)
    nodes = (math.cos(math.pi * (i + 0.5) / n) for i in range(n))
    return sum(g(t) * root(t) / n / (t - x) for t in nodes)


for _g, _f in ((right_end, lambda x: 1), (left_end, lambda x: 1), (neither, lambda x: 1), (both, lambda x: x),
               (shifted, lambda x: x)):
    for _k in (11, 50, 80):
        assert abs(transform(_g, _k) - _f(math.cos(math.pi * _k / 96))) < 1e-10

ALT = ("Two panels over the interval from -1 to 1. Left, three rising curves that do not meet. The lowest one ends at 0 at the "
       "right end, the highest one begins at 0 at the left end, and the middle one goes to minus infinity at the left end and "
       "to plus infinity at the right end. Right, the lower half of an ellipse with the value 0 at both ends, and a second "
       "curve above it that goes to plus infinity at both ends.")
M = 3.0


def limit(g, a, b):
    """The point between a (|g| < M) and b (|g| > M) with |g| = M."""
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if abs(g(m)) < M else (a, m)
    return a


@figure("n24-siec-ends", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def ends(left, right):
    e = 1 - 1e-9
    for c in (left, right):
        c.axes(-1.1, 1.15, -M, M, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[-2, 2], over=0.05, zero="",
               bare=("x-1", "x1"))
        c.label((-1, 0), "-1", pos="below left", size="footnotesize", gap=3)
        c.label((1, 0), "1", pos="above right", size="footnotesize", gap=3)
        for x in (-1, 1):
            c.construction((x, -M), (x, M), dash="dashed")
    left.function(right_end, limit(right_end, 0, -e), 1, n=400, color="series1", width=1.4)
    left.function(left_end, -1, limit(left_end, 0, e), n=400, color="series2", width=1.4)
    left.function(neither, limit(neither, 0, -e), limit(neither, 0, e), n=400, color="ink", width=1.1)
    left.label((-0.35, left_end(-0.35)), r"\sqrt{\frac{1 + x}{1 - x}}", pos="above left", size="footnotesize", color="series2",
               gap=5)
    left.label((0.3, right_end(0.3)), r"-\sqrt{\frac{1 - x}{1 + x}}", pos="below right", size="footnotesize", color="series1",
               gap=5)
    right.function(both, -1, 1, n=400, color="series1", width=1.4)
    right.function(shifted, limit(shifted, 0, -e), limit(shifted, 0, e), n=400, color="ink", width=1.1)
    right.label((0.45, both(0.45)), r"-\sqrt{1 - x^2}", pos="below right", size="footnotesize", color="series1", gap=4)
    right.label((0.02, 1.0), r"-\sqrt{1 - x^2} + \frac{1/2}{\sqrt{1 - x^2}}", pos="above right", size="footnotesize",
                gap=4)
