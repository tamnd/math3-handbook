"""N15, Chapter 11, fig:berg-discs. Discs with their boundary circles in the hypersurface Im w = |z|^2.

The program checks that the end points of the segments satisfy the equation of the hypersurface.
"""

import numpy as np

from mhb.figlib import WIDE, figure

HEIGHTS = (0.06, 0.2, 0.4, 0.62, 0.85)
X = np.linspace(-1.08, 1.08, 121)
for v in HEIGHTS:
    ends = [(-np.sqrt(v), 0.0 + 1j * v), (np.sqrt(v), 0.0 + 1j * v)]
    assert all(np.isclose(w.imag, abs(z) ** 2) for z, w in ends)

ALT = ("A parabola that opens upward, with its lowest point at 0 and the letter M beside it. The part above it is filled. "
       "Five horizontal segments go from one side of the parabola to the other, with a dot at each end. The lower ones "
       "are shorter.")


@figure("n15-berg-discs", size=(WIDE * 0.65, 2.3), alt=ALT)
def discs(c):
    c.view(-1.35, 1.45, -0.12, 1.42)
    c.region(np.column_stack([X, X ** 2]), k=0.9)
    c.axes(-1.2, 1.2, 0, 1.2, xlabel="", ylabel=r"\operatorname{Im} w", xticks=(), yticks=(), zero="", over=0.1)
    c.label((1.3, 0), r"\operatorname{Re} z", pos="below", size="footnotesize", gap=3)
    c.path(np.column_stack([X, X ** 2]), color="ink", width=1.4)
    for v in HEIGHTS:
        c.path([(-np.sqrt(v), v), (np.sqrt(v), v)], color="accent", width=1.1)
        for x in (-np.sqrt(v), np.sqrt(v)):
            c.point((x, v), r=1.5)
    c.label((1.04, 1.04 ** 2), "M", pos="right", size="footnotesize", gap=4)
