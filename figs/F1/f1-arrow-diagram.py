"""F1, Chapter 5, fig:fun-arrow-diagram. The squaring function from {-2, -1, 0, 1, 2} to {0, 1, 2, 3, 4}.

Each element of the domain sends one arrow to its square. Two arrows can end at the same element (at 1 and at 4), and
some elements of the codomain receive no arrow (2 and 3); the range is {0, 1, 4}, shaded. The method: the program
computes the pairs (x, x^2), checks with is_function of _f1.py that each element of A has exactly one arrow, and
computes the range from the pairs.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f1 import is_function, mapping  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A = [-2, -1, 0, 1, 2]
B = [0, 1, 2, 3, 4]
PAIRS = [(x, x * x) for x in A]
assert is_function(A, B, PAIRS)
RANGE = sorted({y for _, y in PAIRS})
assert RANGE == [0, 1, 4]

ALT = ("Two ovals, A on the left with -2, -1, 0, 1, 2 from top to bottom, and B on the right with 0, 1, 2, 3, 4. "
       "Arrows go from -2 and 2 to 4, from -1 and 1 to 1, and from 0 to 0. The dots 0, 1 and 4 of B are marked; "
       "2 and 3 receive no arrow.")


@figure("f1-arrow-diagram", size=(2.8, 2.2), alt=ALT)
def arrow_diagram(c):
    pa, pb = mapping(c, A, B, PAIRS, xa=0.0, xb=2.0, gap=0.48)
    for y in RANGE:
        c.point(pb[y], color="accent", r=2.4)
    c.label((1.0, 1.25), "f", pos="above")
