"""A6, Chapter 1, fig:lmod-idempotent-summand. The idempotent e = (1 1; 0 0) splits R^2 into its image and kernel.

The image of e is the line R e1 and its kernel is the line through (1, -1). A vector m is the sum of em on the first
line and (1 - e)m on the second, drawn as a parallelogram. The program checks that e^2 = e, that the image and the
kernel are the lines of the caption, and that the two parts add up to m.
"""

import numpy as np

from mhb.figlib import figure

E = np.array([[1, 1], [0, 0]])
I2 = np.eye(2, dtype=int)
assert (E @ E == E).all()
assert (E @ np.array([1, -1]) == 0).all()                  # (1, -1) spans the kernel
assert (E @ np.array([0, 1]) == np.array([1, 0])).all()    # the image is the line R e1
M = np.array([1, 2])
EM, FM = E @ M, (I2 - E) @ M
assert (EM == np.array([3, 0])).all() and (FM == np.array([-2, 2])).all() and (EM + FM == M).all()
assert (E @ FM == 0).all() and ((I2 - E) @ EM == 0).all()   # each part lies on its line

ALT = ("A thick horizontal line through the origin of the plane is the image of e, marked e M equals R e 1. A second "
       "thick line through the origin falls from upper left to lower right and is marked kernel of e. An arrow m "
       "goes from the origin to the point (1, 2). Arrows em, to (3, 0) on the first line, and (1 - e)m, to (-2, 2) "
       "on the second line, are the sides of a dashed parallelogram whose diagonal is m.")


@figure("a6-lmod-idempotent-summand", size=(3.4, 2.1), alt=ALT)
def idempotent_summand(c):
    c.segment((-3.4, 0), (3.9, 0), color="series1", width=1.0)
    c.label((-3.4, 0), r"eM = \mathbb{R}e_1", pos="above right", color="series1", size="footnotesize")
    c.segment((-3.0, 3.0), (1.2, -1.2), color="series2", width=1.0)
    c.label((-3.0, 3.0), r"(1 - e)M = \ker e", pos="right", color="series2", size="footnotesize")
    c.segment(tuple(EM), tuple(M), color="muted", width=0.5, dash="dashed")
    c.segment(tuple(FM), tuple(M), color="muted", width=0.5, dash="dashed")
    c.arrow((0, 0), tuple(M), color="ink", width=1.1, label="m", pos="above right")
    c.arrow((0, 0), tuple(EM), color="series1", width=1.1, label="em", pos="below")
    c.arrow((0, 0), tuple(FM), color="series2", width=1.1, label="(1 - e)m", pos="below left")
    c.point((0, 0), "0", pos="below", r=1.5)
