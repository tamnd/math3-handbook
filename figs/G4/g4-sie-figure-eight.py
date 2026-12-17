"""G4, Chapter 3, fig:sie-figure-eight.

Two panels. (a) The figure eight beta(t) = (sin 2t, sin t), t in (-pi, pi), with the disc of radius 0.5 about the
origin. The part of the curve inside the disc is a cross of two arcs, not one arc. (b) The parameter interval
(-pi, pi) on a line, with the set of the t where |beta(t)| < 0.5 marked: three intervals, one about 0 and one at
each end. So beta maps the open set (-0.2, 0.2) to a set that is not open in the image: points near the ends of the
interval come as close as we like to beta(0).

The program checks that the set {t : |beta(t)| < 0.5} has exactly three components on a fine grid, one containing 0
and two touching the ends.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R = 0.5
T = np.linspace(-math.pi + 1e-4, math.pi - 1e-4, 4001)
B = np.array([(math.sin(2 * t), math.sin(t)) for t in T])
IN = np.hypot(B[:, 0], B[:, 1]) < R
RUNS = []
i = 0
while i < len(T):
    if IN[i]:
        j = i
        while j + 1 < len(T) and IN[j + 1]:
            j += 1
        RUNS.append((T[i], T[j]))
        i = j + 1
    else:
        i += 1
assert len(RUNS) == 3
assert RUNS[0][0] == T[0] and RUNS[2][1] == T[-1] and RUNS[1][0] < 0 < RUNS[1][1]

ALT = ("Two panels. On the left, a figure eight curve with a small shaded disc about its crossing point; inside the "
       "disc the curve forms a cross. The arc through the crossing at time zero is drawn darker, and the two arcs "
       "near the ends of the parameter interval in another colour. On the right, the open interval from minus pi to "
       "pi on a line, with three marked pieces: one about zero and one at each end.")


@figure("g4-sie-figure-eight", size=(FULL, 2.0), panels=2, ratios=(1, 1.6), share=False, alt=ALT)
def figure_eight(a, b):
    a.region([(R * math.cos(s), R * math.sin(s)) for s in np.linspace(0, 2 * math.pi, 90)], color="series4", k=0.85)
    a.circle((0, 0), R, color="series4", width=0.5)
    a.curve(B, color="muted", width=0.9)
    mid = (T > RUNS[1][0]) & (T < RUNS[1][1])
    a.curve(B[mid], color="series1", width=1.4)
    a.curve(B[T < RUNS[0][1]], color="series2", width=1.4)
    a.curve(B[T > RUNS[2][0]], color="series2", width=1.4)
    a.point((0, 0))
    a.label((0.95, 0.75), r"\beta", pos="right", size="footnotesize")
    b.view(-3.6, 3.6, -0.5, 0.5)
    b.segment((-math.pi, 0), (math.pi, 0), color="muted", width=0.6)
    b.point((-math.pi, 0), hollow=True)
    b.point((math.pi, 0), hollow=True)
    b.segment((RUNS[1][0], 0), (RUNS[1][1], 0), color="series1", width=2.0)
    b.segment((RUNS[0][0], 0), (RUNS[0][1], 0), color="series2", width=2.0)
    b.segment((RUNS[2][0], 0), (RUNS[2][1], 0), color="series2", width=2.0)
    b.label((-math.pi, 0), r"-\pi", pos="below", size="footnotesize")
    b.label((math.pi, 0), r"\pi", pos="below", size="footnotesize")
    b.label((0, 0), "0", pos="below", size="footnotesize")
