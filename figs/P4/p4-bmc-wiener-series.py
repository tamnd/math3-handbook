"""P4, Chapter 10, fig:bmc-wiener-series. Partial sums of Wiener's series with 4, 16 and 256 sines.

One sequence of normal coefficients from seed 6 serves all three panels. The grey curve in the first two panels is the
sum with 256 sines.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bmc import thin, wiener

XI = np.random.default_rng(6).standard_normal(257)
T = np.linspace(0, 1, 1025)
SUMS = {n: wiener(XI[:n + 1], T) for n in (4, 16, 256)}
assert all(-0.5 < float(s.min()) and float(s.max()) < 2.5 for s in SUMS.values())
assert all(abs(s[0]) < 1e-12 and abs(s[-1] - XI[0]) < 1e-9 for s in SUMS.values())

ALT = ("Three panels over the times from 0 to 1. A smooth wave with 4 sines, a curve with 16 sines and more bends, and a "
       "ragged curve with 256 sines. The ragged curve is also drawn in grey behind the first two, which follow its "
       "large shape. All curves start at 0 and end at the same height.")


@figure("p4-bmc-wiener-series", size=(FULL, 1.75), panels=3, share=False, aspect="auto", alt=ALT)
def series(*panels):
    for c, n in zip(panels, (4, 16, 256)):
        c.axes(0, 1, -0.5, 2.5, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[1, 2], over=0.13, zero="")
        if n < 256:
            c.path(thin(T, SUMS[256], 250), color="muted", width=0.4)
        c.curve([(float(t), round(float(y), 4)) for t, y in zip(T[::4 if n < 256 else 1], SUMS[n][::4 if n < 256 else 1])],
                color="series1", width=1.1 if n < 256 else 0.6)
        c.caption = f"$k \\le {n}$"
