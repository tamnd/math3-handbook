"""P4, Chapter 10, fig:bmc-planar. A simulated planar Brownian path and its rotation by 60 degrees.

Two independent paths with 4096 steps come from the generator of seed 8. The program checks that the rotation keeps
each distance from 0.
"""

import numpy as np
from mhb.figlib import FULL, figure

N = 4096
B = np.vstack([np.zeros(2), np.cumsum(np.random.default_rng(8).standard_normal((N, 2)) / np.sqrt(N), axis=0)])
c60, s60 = 0.5, np.sqrt(3) / 2
R = B @ np.array([[c60, -s60], [s60, c60]]).T
assert np.allclose(np.hypot(*B.T), np.hypot(*R.T))

ALT = ("Two panels, each with a tangled path in the plane that starts at the origin. A dot marks the start and a "
       "second dot marks the end. The path of the second panel is the first one turned by 60 degrees to the left.")


@figure("p4-bmc-planar", size=(FULL, 2.3), panels=2, alt=ALT)
def planar(*panels):
    r = 1.05 * float(max(np.abs(B).max(), np.abs(R).max()))
    for c, P in zip(panels, (B, R)):
        lo, hi = np.minimum(P.min(axis=0), 0) - 0.1, np.maximum(P.max(axis=0), 0) + 0.1
        c.path([(lo[0], 0), (hi[0], 0)], color="muted", width=0.4)
        c.path([(0, lo[1]), (0, hi[1])], color="muted", width=0.4)
        c.path([(round(float(x), 4), round(float(y), 4)) for x, y in P], color="series1", width=0.35)
        c.point((0, 0), color="ink", r=1.9)
        c.point(tuple(float(v) for v in P[-1]), color="series2", r=1.9)
        c.label((0, 0), "0", pos="below left", size="footnotesize", halo=True)
        c.label(tuple(float(v) for v in P[-1]), "B_1" if P is B else "Q B_1", size="footnotesize", color="series2", halo=True)
