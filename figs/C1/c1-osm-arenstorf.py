"""C1, Chapter 10, fig:osm-arenstorf. The Arenstorf orbit of the restricted three-body problem (Hairer, Norsett and
Wanner, Section II.0), in coordinates that turn with the earth at (-mu, 0) and the moon at (1 - mu, 0),
mu = 0.012277471. The curve is the solution by the Dormand-Prince pair with tol = 1e-12. The dots are the points
accepted by the same pair with tol = 1e-6. The program checks that the run with tol = 1e-12 closes the orbit to 1e-6
after one period, that the run with tol = 1e-6 takes between 100 and 200 steps, and that more than a quarter of these
steps start within distance 0.1 of the moon, while these steps cover less than 2 percent of the period."""

import math

import numpy as np

from _osm import ARENSTORF_T, ARENSTORF_Y0, MU, arenstorf, dopri
from mhb.figlib import WIDE, figure

_, FINE, _, _ = dopri(arenstorf, 0, ARENSTORF_T, ARENSTORF_Y0, 1e-12, 1e-4)
assert np.max(np.abs(FINE[-1] - ARENSTORF_Y0)) < 1e-6, FINE[-1]
TS, YS, EV, REJ = dopri(arenstorf, 0, ARENSTORF_T, ARENSTORF_Y0, 1e-6, 1e-3)
NEAR = [math.hypot(y[0] - 1 + MU, y[1]) < 0.1 for y in YS[:-1]]
TIME = sum(t1 - t0 for t0, t1, near in zip(TS[:-1], TS[1:], NEAR) if near) / ARENSTORF_T
assert 100 <= len(TS) - 1 <= 200 and sum(NEAR) > (len(TS) - 1) / 4 and TIME < 0.02, (len(TS), sum(NEAR), TIME)

ALT = (f"The plane of the earth and the moon, y1 across from -1.4 to 1.2 and y2 up from -1.2 to 1.2. The earth is a "
       f"large dot at the origin and the moon a small dot at (0.99, 0). The accent curve is the orbit: it starts at "
       f"(0.994, 0), close to the moon, turns around the moon in a small narrow loop, and makes three large loops, "
       f"above, to the left of and below the earth, crossing itself near (-0.6, 0). Black dots mark the "
       f"{len(TS) - 1} steps of the run with tolerance 10^-6: they are evenly spaced on the large loops and crowd "
       f"together in the small loop at the moon.")


@figure("c1-osm-arenstorf", size=(WIDE, 2.9), aspect="equal", alt=ALT)
def plot(c):
    c.axes(-1.45, 1.25, -1.25, 1.25, xlabel="y_1", ylabel="y_2", xticks=[-1], yticks=[-1, 1], over=0.1)
    c.polyline([(y[0], y[1]) for y in FINE], color="accent", width=1.0)
    for y in YS:
        c.point((y[0], y[1]), r=0.9)
    c.point((-MU, 0), r=3.0, color="muted")
    c.point((1 - MU, 0), r=1.8, color="muted")
    c.label((-MU, 0), "\\text{earth}", pos="below right", size="footnotesize", gap=4)
    c.label((1 - MU, 0), "\\text{moon}", pos="below right", size="footnotesize", gap=4)
