"""P4, Chapter 11, fig:bpth-inversion. A path B and its time inversion X(t) = t B(1/t) on [0, 4].

The times are k/256 for k = 1, ..., 1024 and their inverses. This set does not change under t -> 1/t, so both curves
use the same values. The program checks this and that the curves agree at the time 1.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bpth import at_times, thin

GRID = np.arange(1, 1025) / 256
T = np.unique(np.concatenate([GRID, 1 / GRID]))
assert np.allclose(np.sort(1 / T), T, rtol=1e-12)
B = at_times(6, T)
X = T * B[::-1]
ONE = int(np.flatnonzero(T == 1.0)[0])
assert X[ONE] == B[ONE]
SEEN = T <= 4
assert min(B[SEEN].min(), X[SEEN].min()) > -0.4 and max(B[SEEN].max(), X[SEEN].max()) < 4
PIECES = [(0, 0.25, "muted"), (0.25, 1, "series1"), (1, 4, "series2")]
OTHER = {"muted": "muted", "series1": "series2", "series2": "series1"}

ALT = ("Two panels with one ragged curve each over the times from 0 to 4. The part of the first curve over the times from "
       "1 to 4 has the colour of the short part of the second curve from one quarter to 1, and the "
       "part of the first curve from one quarter to 1 has the colour of the second one from 1 to 4. "
       "A dot marks the same height at the time 1 in both panels.")


@figure("p4-bpth-inversion", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def inversion(*panels):
    for c, y, name in zip(panels, (B, X), ("B_t", "X_t")):
        c.axes(0, 4, -0.4, 4, xlabel="t", ylabel=name, xticks=[1, 2, 3, 4], yticks=[1, 2, 3], over=0.3, zero="")
        for lo, hi, col in PIECES:
            pick = (T >= lo) & (T <= hi)
            t, v = T[pick], y[pick]
            if lo == 0:
                t, v = np.concatenate([[0], t]), np.concatenate([[0], v])
            c.curve(thin(t, v, 300), color=col if name == "B_t" else OTHER[col], width=0.6)
        c.point((1, round(float(y[ONE]), 5)), r=1.5)
