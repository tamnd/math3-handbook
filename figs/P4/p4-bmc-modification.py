"""P4, Chapter 10, fig:bmc-modification. A Brownian path and a modification with one jump at a random time U.

The generator of seed 3 gives the 4096 steps of the path and then the time U. The value at U comes from the nearest
grid time. The program prints nothing and checks the value of U that the caption names.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bmc import thin

N = 4096
rng = np.random.default_rng(3)
B = np.concatenate([[0.0], np.cumsum(rng.standard_normal(N) / np.sqrt(N))])
U = float(rng.uniform())
AT = float(B[round(U * N)])
assert abs(U - 0.832) < 5e-4
LOW, HIGH = float(B.min()), float(B.max())
assert LOW > -0.5 and max(HIGH, AT + 1) < 2.2

ALT = ("Two panels with the same ragged path over the times from 0 to 1. In the second panel the path has a hole at the "
       "time U, and a dot one unit above the hole shows the value of the modification at this time.")


@figure("p4-bmc-modification", size=(FULL, 1.8), panels=2, share=False, aspect="auto", alt=ALT)
def modification(a, b):
    for c, name in ((a, "B_t"), (b, "B'_t")):
        c.axes(0, 1, -0.5, 2.2, xlabel="t", ylabel=name, xticks=[0.5, 1], yticks=[1, 2], over=0.08, zero="")
        c.curve(thin(np.linspace(0, 1, N + 1), B), color="series1", width=0.6)
    b.path([(U, 0), (U, AT + 1)], color="muted", width=0.5, dash="dashed")
    b.point((U, AT), color="series1", hollow=True, r=1.7)
    b.point((U, AT + 1), color="series2", r=1.7)
    b.label((U, 0), "U", pos="below", size="footnotesize")
