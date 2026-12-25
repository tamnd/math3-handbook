"""P4, Chapter 10, fig:bmc-three-constructions. Three constructions at a coarse and at a fine stage.

(a) Levy's midpoints from seed 11 at the levels 3 and 12. (b) A path of independent steps from seed 12 at the dyadic
times of the levels 3 and 12. (c) Wiener's series from seed 13 with 8 and with 4096 sines.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bmc import levy, thin, walk, wiener

lev = levy(np.random.default_rng(11), 12)
w = walk(12, 12)
xi = np.random.default_rng(13).standard_normal(4097)
T = np.linspace(0, 1, 4097)
PAIRS = [((np.linspace(0, 1, 9), lev[3]), (T, lev[12])),
         ((np.linspace(0, 1, 9), w[::512]), (T, w)),
         ((T[::16], wiener(xi[:9], T[::16])), (T, wiener(xi, T)))]
assert np.allclose(lev[12][::512], lev[3])
for _, (t, y) in PAIRS:
    assert -0.9 < float(y.min()) and float(y.max()) < 2

ALT = ("Three panels over the times from 0 to 1, each with a ragged grey path and a simple curve through its large "
       "shape. In the first two the simple curve is a broken line with nine dots on the grey path. In the third one "
       "it is a smooth wave that follows the grey path without meeting it everywhere.")


@figure("p4-bmc-three-constructions", size=(FULL, 1.75), panels=3, share=False, aspect="auto", alt=ALT)
def three(*panels):
    for i, (c, ((t0, y0), (t1, y1)), words) in enumerate(zip(panels, PAIRS, ("midpoints", "dyadic times", "sines"))):
        c.axes(0, 1, -0.9, 2.2, xlabel="t", ylabel="", xticks=[0.5, 1] if i < 2 else [1], yticks=[1, 2], over=0.13, zero="")
        c.path(thin(t1, y1, 300), color="muted", width=0.4)
        c.curve([(float(t), round(float(y), 4)) for t, y in zip(t0, y0)], color="series1", width=1.1)
        if i < 2:
            for t, y in zip(t0, y0):
                c.point((float(t), float(y)), color="series1", r=1.3)
        c.caption = words
