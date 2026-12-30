"""F11, Chapter 12, fig:hlea-two-equalities. The equality of Lean and the identity type of this book.

Two panels with the points a and b. On the left one line joins them, since two proofs p and q are the same term up to
definition. On the right two arcs p and q join them, and a dashed line between the arcs stands for the type p = q.
The program checks that both arcs run from a to b and that they meet only at their ends.
"""

import math

import numpy as np

from mhb.figlib import figure

W, H = 4.9, 1.75
Y = 0.68
LEFT = (np.array([0.45, Y]), np.array([1.95, Y]))
RIGHT = (np.array([2.95, Y]), np.array([4.45, Y]))


def arc(h, m=61):
    a, b = RIGHT
    t = np.linspace(0, 1, m)[:, None]
    return a + t * (b - a) + h * np.sin(math.pi * t) * np.array([0.0, 1.0])


UP, DOWN = arc(0.36), arc(-0.36)
for x in (UP, DOWN):
    assert np.allclose(x[0], RIGHT[0]) and np.allclose(x[-1], RIGHT[1])
assert np.all(UP[1:-1, 1] > DOWN[1:-1, 1])

ALT = ("Two panels, each with the points a and b. On the left, under the heading a = b : Prop, one line joins a and b, "
       "with the label p identical to q. On the right, under the heading a = b : U, two arcs p and q go from a to b, "
       "and a dashed line between them has the label p = q.")


@figure("f11-hlea-two-equalities", size=(W, H), alt=ALT)
def two(c):
    c.view(0, W, 0, H)
    a, b = LEFT
    c.path([a, b], color="ink", width=1.4)
    c.label((a + b) / 2, r"p \equiv q", pos="above", color="ink", size="footnotesize")
    c.point(a, "a", pos="below", size="footnotesize")
    c.point(b, "b", pos="below", size="footnotesize")
    c.label(((a + b)[0] / 2, H - 0.22), r"a = b : \mathtt{Prop}", pos="center", size="footnotesize")
    c.path([(W / 2, 0.15), (W / 2, H - 0.1)], color="light", width=0.4)
    a, b = RIGHT
    c.path(UP, color="series1", width=1.1)
    c.path(DOWN, color="series2", width=1.1)
    c.path([UP[30] - (0, 0.05), DOWN[30] + (0, 0.05)], color="muted", width=0.7, dash="dashed")
    c.label(UP[30], "p", pos="above", color="series1", size="footnotesize")
    c.label(DOWN[30], "q", pos="below", color="series2", size="footnotesize")
    c.label((a + b) / 2, "p = q", pos="right", color="muted", size="footnotesize")
    c.point(a, "a", pos="left", size="footnotesize")
    c.point(b, "b", pos="right", size="footnotesize")
    c.label(((a + b)[0] / 2, H - 0.22), r"a = b : \mathcal{U}", pos="center", size="footnotesize")
