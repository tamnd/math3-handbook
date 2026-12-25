"""P5, Chapter 1, fig:entr-binary. The binary entropy function h with three marked values.

The program checks h(0.1) = 0.469, h(0.2) = 0.722 and h(0.5) = 1, and the symmetry about 1/2.
"""

from math import isclose, log2

import numpy as np

from mhb.figlib import FULL, figure


def h(p):
    return sum(-q * log2(q) for q in (p, 1 - p) if q > 0)


assert isclose(h(0.1), 0.469, abs_tol=5e-4) and isclose(h(0.2), 0.722, abs_tol=5e-4) and h(0.5) == 1
assert all(isclose(h(p), h(1 - p)) for p in np.linspace(0, 1, 101))

ALT = ("The graph of h on the interval from 0 to 1: an arch that starts at 0, rises steeply, has its top 1 at 1/2, and "
       "falls to 0 at 1. Dots at 0.1, 0.2 and 0.5 have the heights 0.469, 0.722 and 1, with dashed lines to the axes.")


@figure("p5-entr-binary", size=(0.8 * FULL, 2.4), aspect="auto", alt=ALT)
def binary(c):
    marks = [0.1, 0.2, 0.5]
    c.axes(0, 1, 0, 1.05, xlabel="p", ylabel="h(p)", xticks=[*marks, 1], yticks=[h(p) for p in marks],
           xticklabels=["0.1", "0.2", r"\tfrac12", "1"], yticklabels=["0.469", "0.722", "1"], over=0.06)
    for p in marks:
        c.helper((p, 0), (p, h(p)))
        c.helper((0, h(p)), (p, h(p)))
    half = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, 161))   # more points near the two ends
    c.curve([(p, h(p)) for p in half])
    for p in marks:
        c.point((p, h(p)))
