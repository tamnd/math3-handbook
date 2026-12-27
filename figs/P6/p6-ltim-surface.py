"""P6, Chapter 9, fig:ltim-surface. The field (a, t) -> L^a_t of one Brownian path, as profiles in the level.

The path of ex:ltim-one-path (seed 2110, 2^16 steps on [0, 1], examples/P6/localtime). The local times L^a_t come from
the sums of TanakaLocalTime at the levels a = -1.2, -1.19, ..., 0.6. The curves are the profiles a -> L^a_t at the
times t = 0.25 (solid), 0.5 (dashed), 0.75 (dotted) and 1 (dash dot). Each profile is continuous in a, a later profile
lies above an earlier one, and the area under the profile at t is close to t: 0.01 sum_a L^a_1 = 0.9970. The largest
local time at t = 1 is 2.0199, at a = -0.15.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _ltim import STEPS, path, tanaka

X = path(2110)
LEVELS = np.round(np.arange(-120, 61) * 0.01, 2)
TIMES = [0.25, 0.5, 0.75, 1.0]
DASH = ["solid", "dashed", "dotted", "dash dot"]
PROFILES = np.array([[tanaka(X, a)[int(t * STEPS)] for t in TIMES] for a in LEVELS]).T

assert abs(PROFILES[-1].max() - 2.0199) < 1e-4 and abs(LEVELS[PROFILES[-1].argmax()] + 0.15) < 1e-9
assert abs(PROFILES[-1].sum() * 0.01 - 0.9970) < 1e-4
assert all(abs(PROFILES[i].sum() * 0.01 - t) < 0.02 for i, t in enumerate(TIMES))
assert np.all(np.diff(PROFILES, axis=0) > -1e-12) and PROFILES.max() < 2.1

ALT = ("Four ragged curves over the levels from -1.2 to 0.6, each at 0 near both ends. They lie one above the "
       "other in the order solid, dashed, dotted, dash-dot, and they coincide over stretches of levels. The solid "
       "curve is 0 outside about -0.27 to 0.36 and peaks at about 1.3 near -0.15. The dash-dot curve is the highest; "
       "it peaks at about 2 near -0.15 and has smaller peaks of about 1.1 near -0.9 and -0.8.")


@figure("p6-ltim-surface", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def surface(c):
    c.axes(-1.2, 0.6, 0, 2.2, xlabel="a", ylabel="", xticks=[-1, -0.5, 0.5], yticks=[1, 2], over=0.06,
           origin=(-1.2, 0), zero="")
    for i, t in enumerate(TIMES):
        pts = [(float(a), round(float(v), 4)) for a, v in zip(LEVELS, PROFILES[i])]
        c.curve(pts, color=f"series{i + 1}", width=0.7, dash=DASH[i])
