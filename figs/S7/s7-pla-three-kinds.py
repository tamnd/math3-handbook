"""S7, Chapter 1, fig:pla-three-kinds. The three straight paths of Section 1: (a) the line segment AB stops at both
ends; (b) the line CD goes on past both points, so it has an arrow head at each end; (c) the ray EF starts at E and
goes on past F, so it has one arrow head.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_pla import dot, kid, line_through, ray  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A, B = (0.3, 0.3), (3.3, 1.1)
C, D = (0.9, 0.3), (2.9, 1.0)
E, F = (0.3, 0.3), (2.4, 0.9)


@figure("s7-pla-three-kinds", size=(FULL, 1.25), panels=3, share=True, alt="Three straight paths. A line segment AB with a dot at each end. A line through C and D with an arrow head at each end. A ray that starts at E, goes through F and has an arrow head at one end.")
def pla_three_kinds(a, b, c):
    for k in (a, b, c):
        kid(k)
    a.segment(A, B, color="accent", width=1.4)
    dot(a, A, "A", "below")
    dot(a, B, "B", "above")
    a.caption = "line segment AB"
    line_through(b, C, D, over=0.7, color="accent", width=1.4)
    dot(b, C, "C", "below")
    dot(b, D, "D", "above")
    b.caption = "line CD"
    end = ray(c, E, F, over=1.1, color="accent", width=1.4)
    assert end[0] < 3.7
    dot(c, E, "E", "below")
    dot(c, F, "F", "above")
    c.caption = "ray EF"
