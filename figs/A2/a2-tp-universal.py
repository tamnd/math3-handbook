"""A2, Chapter 11, fig:tp-universal. The universal property of the tensor product as a triangle of maps.

The bilinear map (v, w) -> v (x) w goes across the top; a bilinear map beta goes down the left side to U; the linear map
beta~ closes the triangle, and beta = beta~ o (x). The program places the three corners of an equal sided triangle.
"""

import math

from mhb.figlib import WIDE, figure

A, B, C = (0.0, 0.0), (3.4, 0.0), (1.7, -1.7 * math.sqrt(3) * 0.75)

ALT = ("A triangle of arrows. Top left V times W, top right V tensor W, bottom U. The top arrow is the tensor map, the "
       "left arrow is a bilinear map beta, and a dashed arrow from V tensor W down to U is the linear map beta tilde.")


@figure("a2-tp-universal", size=(WIDE, 1.7), alt=ALT)
def universal(c):
    c.label(A, r"V \times W", pos="center")
    c.label(B, r"V \otimes W", pos="center")
    c.label(C, "U", pos="center")
    g = 0.55
    c.arrow((A[0] + g, A[1]), (B[0] - g, B[1]), label=r"\otimes", pos="above", at=0.5)
    d = (C[0] - A[0], C[1] - A[1])
    n = math.hypot(*d)
    c.arrow((A[0] + 0.3 * d[0] / n, A[1] + 0.3 * d[1] / n), (C[0] - 0.25 * d[0] / n, C[1] - 0.25 * d[1] / n),
            label=r"\beta \text{ bilinear}", pos="left", at=0.5)
    e = (C[0] - B[0], C[1] - B[1])
    c.arrow((B[0] + 0.3 * e[0] / n, B[1] + 0.3 * e[1] / n), (C[0] - 0.25 * e[0] / n, C[1] - 0.25 * e[1] / n),
            color="accent", dash="dashed", label=r"\tilde\beta \text{ linear}", pos="right", at=0.5)
