"""P8, Chapter 1, fig:sgv-degrees. The degrees of two random graphs G(n, p) with n = 1,000, divided by the mean d.

Panel (a): p = 1/2, d = 499.5. Panel (b): p = 5/999, d = 5. The generator of numpy with the seed 1 decides for each
pair of vertices. The program checks that all degrees of (a) are within 15 percent of d, and that the degrees of (b)
run from 0 to more than 2d.
"""

import numpy as np

from mhb.figlib import FULL, figure

N = 1000
rng = np.random.default_rng(1)


def degrees(p):
    a = np.triu(rng.random((N, N)) < p, 1)
    return a.sum(axis=0) + a.sum(axis=1)


DENSE = degrees(0.5) / 499.5
SPARSE = degrees(5 / 999) / 5
assert np.abs(DENSE - 1).max() < 0.15
assert np.allclose(SPARSE.min(), 0) and SPARSE.max() > 2
TOP = 3.0
assert SPARSE.max() <= TOP
HALF = 3.4      # half the side of a dot in units of i: a dot is a square of about 1 pt, one short path in the SVG

ALT = ("Two panels with 1,000 dots each, one for each vertex, at the height of its degree divided by the mean. (a) The "
       "dots form a narrow band around 1. (b) The dots lie on horizontal rows from 0 to more than 2.")


@figure("p8-sgv-degrees", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def graph_degrees(a, b):
    for c, d, col in ((a, DENSE, "series1"), (b, SPARSE, "series1")):
        c.axes(0, 1070, 0, TOP + 0.2, xlabel="i", ylabel="", xticks=[250, 500, 750, 1000], yticks=[0, 1, 2, 3],
               origin=(0, 0), over=0.0, zero="")
        c.segment((0, 1), (1040, 1), color="ink", width=0.6, dash="dashed")
        for i, y in enumerate(d):
            c.segment((i + 1 - HALF, float(y)), (i + 1 + HALF, float(y)), color=col, width=1.0)
    a.caption = r"$D_i/d$ for $d = 499.5$"
    b.caption = r"$D_i/d$ for $d = 5$"
