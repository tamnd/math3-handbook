"""S15, Chapter 9, fig:par-opening (index.md).

The nine measured heights of a drop of water at t = 0, 0.1, ..., 0.8 s, and the curve h = 0.5 + 4t - 5t^2 through them,
continued to the pool at t = (4 + sqrt 26)/10, about 0.91 s. The highest point (0.4, 1.3) is marked.
"""
from math import sqrt

from mhb.figlib import WIDE, figure

h = lambda t: 0.5 + 4 * t - 5 * t * t
TS = [k / 10 for k in range(9)]
HS = [0.5, 0.85, 1.1, 1.25, 1.3, 1.25, 1.1, 0.85, 0.5]
assert all(abs(h(t) - y) < 1e-9 for t, y in zip(TS, HS))
LAND = (4 + sqrt(26)) / 10
assert abs(h(LAND)) < 1e-9


@figure("s15-par-opening", size=(WIDE, 2.6), aspect="auto", alt="Nine dots that rise from height 0.5 to 1.3 and fall back to 0.5, at equal time steps, with a smooth arch through them. The arch continues down to the time axis near 0.91 seconds. The top of the arch is at time 0.4 and height 1.3.")
def opening(c):
    c.axes(-0.05, 1.05, -0.1, 1.55, xlabel="t", ylabel="h", xticks=[0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0.5, 1.0, 1.5], grid=True)
    c.function(h, 0, LAND, color="ink")
    for t, y in zip(TS, HS):
        c.point((t, y), color="accent")
    c.label((0.4, 1.3), "(0.4, 1.3)", pos="above", size="footnotesize")
    c.point((LAND, 0), color="ink", hollow=True)
    c.label((LAND, 0), r"t \approx 0.91", pos="above right", size="footnotesize")
    c.label((0.75, 1.3), "h = 0.5 + 4t - 5t^2", pos="right", size="footnotesize")
