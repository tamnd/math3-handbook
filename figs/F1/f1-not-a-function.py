"""F1, Chapter 5, fig:fun-not-a-function. Two rules that are not functions, and a curve that is not a graph.

(a) The element 2 has two arrows. (b) The element 3 has no arrow. (c) The unit circle meets the vertical line
x = 1/2 in two points, so it is not the graph of a function of x. The method: is_function of _f1.py rejects the pairs
of (a) and (b), and the program checks that both points of (c) lie on the circle.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from _f1 import is_function, mapping  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

A = [1, 2, 3]
B = ["a", "b", "c"]
TWO = [(1, "a"), (2, "b"), (2, "c"), (3, "c")]
NONE = [(1, "b"), (2, "b")]
assert not is_function(A, B, TWO) and not is_function(A, B, NONE)
X = 0.5
Y = math.sqrt(1 - X * X)
assert abs(X * X + Y * Y - 1) < 1e-12

ALT = ("Three panels. (a) An arrow diagram from {1, 2, 3} to {a, b, c} where 2 sends arrows to both b and c. "
       "(b) An arrow diagram where 1 and 2 go to b and 3 has no arrow. (c) The unit circle with a dashed vertical "
       "line at x = 1/2 that meets it twice.")


@figure("f1-not-a-function", size=(FULL, 1.75), panels=3, alt=ALT)
def not_a_function(a, b, c):
    pa, pb = mapping(a, A, B, TWO, gap=0.5, xb=1.7)
    a.point(pa[2], color="accent", r=2.4)
    pa, pb = mapping(b, A, B, NONE, gap=0.5, xb=1.7)
    b.point(pa[3], color="accent", r=2.4)
    c.axes(-1.2, 1.2, -1.2, 1.2, xticks=(), yticks=(), zero="")
    c.circle((0, 0), 1.0, color="ink", width=style.CURVE)
    c.segment((X, -1.3), (X, 1.3), color="muted", dash="dashed")
    c.point((X, Y), color="accent", r=2.2)
    c.point((X, -Y), color="accent", r=2.2)
    c.label((X, -1.3), r"x = \tfrac12", pos="below", size="footnotesize")
    a.caption = "two arrows from 2"
    b.caption = "no arrow from 3"
    c.caption = r"$x^2 + y^2 = 1$"
