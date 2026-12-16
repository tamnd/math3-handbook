"""C1, Chapter 3, fig:itp-chebyshev-points. The Chebyshev points as projections of equally spaced points on a circle.

The points e^(i j pi/n), j = 0, ..., 10, divide the upper half of the unit circle into equal arcs. Their real parts
cos(j pi/10) are the 11 Chebyshev points. The program checks that the gaps between neighbouring points grow from the
ends to the middle: the end gap is 1 - cos(pi/10) and the middle gap is about pi/10.
"""

import math

import numpy as np

from _itp import chebyshev
from mhb.figlib import FULL, figure, style

N = 10
X = chebyshev(N)
G = -np.diff(X)
assert all(G[i] < G[i + 1] for i in range(N // 2 - 1)) and abs(G[0] - (1 - math.cos(math.pi / N))) < 1e-15
assert G[0] < 0.05 and G[N // 2 - 1] > 0.3

ALT = ("A half circle of radius 1 above a segment from -1 to 1. Eleven dots divide the half circle into ten equal "
       "arcs. From each dot a thin dashed line drops straight down to the segment, where an accent dot marks a "
       "Chebyshev point. The accent dots are far apart in the middle and crowd together near -1 and 1.")


@figure("c1-itp-chebyshev-points", size=(FULL * 0.7, 1.95), aspect="equal", alt=ALT)
def chebpts(c):
    c.segment((-1.15, 0), (1.2, 0), width=style.AXIS, arrow="->")
    c.arc((0, 0), 1.0, 0, 180, color="ink", width=style.VECTOR)
    for j in range(N + 1):
        a = j * math.pi / N
        p = (math.cos(a), math.sin(a))
        c.point(p, r=1.4)
        c.segment(p, (p[0], 0), color="muted", width=style.CONSTR, dash="dashed")
        c.point((p[0], 0), r=1.6, color="accent")
    for j in (4, 5):
        c.segment((0, 0), (math.cos(j * math.pi / N), math.sin(j * math.pi / N)), color="muted", width=style.CONSTR)
    c.arc((0, 0), 0.3, 72, 90, color="muted", width=style.CONSTR)
    c.label((0.42 * math.cos(1.414), 0.42 * math.sin(1.414)), r"\tfrac{\pi}{10}", pos="center", size="footnotesize")
    for x, s in [(-1, "-1"), (0, "0"), (1, "1")]:
        c.label((x, 0), s, pos="below", size="footnotesize", gap=4)
    c.view(-1.25, 1.3, -0.25, 1.15)
