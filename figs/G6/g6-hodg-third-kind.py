"""G6, Chapter 4, fig:hodg-third-kind. The flow lines of dz/(z - p) - dz/(z - q) from q to p.

With p = 1 and q = -1 the imaginary part of log((z - p)/(z - q)) is constant on the arcs of circles through p and q. On
such an arc (z - q)/(z - p) = -s e^(i t) with a fixed angle t and s from 0 at q to infinity at p, so
z = (q - p w)/(1 - w) with w = -s e^(i t). The dashed circles are |z - p|/|z - q| = k. The program checks
that the argument is constant on each arc and that the two families meet at right angles.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

P, Q = 1.0, -1.0
ANGLES = [math.radians(d) for d in (0, 30, 60, 90, 120, -30, -60, -90, -120)]
RATIOS = (0.25, 0.5, 1 / 0.5, 1 / 0.25)


def flow(s, t):
    w = -s * cmath.exp(1j * t)
    return (Q - P * w) / (1 - w)


for t in ANGLES:
    for s in (0.2, 1.0, 3.0):
        z = flow(s, t)
        assert abs(cmath.phase((z - Q) / (z - P) / -cmath.exp(1j * t))) < 1e-12
        along = (flow(s * 1.0001, t) - z)
        across = (flow(s, t + 0.0001) - z)          # along the circle of constant ratio
        assert abs((along / across).real / abs(along / across)) < 1e-3

ALT = ("Two points q on the left and p on the right. Nine arcs of circles go from q to p, one of them the straight "
       "segment, four above and four below, each with an arrow towards p. Dashed circles surround p and q, two round "
       "each, and a dashed vertical line lies in the middle. They cross the arcs at right angles.")


def xy(z):
    return (z.real, z.imag)


@figure("g6-hodg-third-kind", size=(FULL * 0.72, 2.7), alt=ALT)
def plot(ax):
    for k in RATIOS:                                # |z - p| = k |z - q|
        c = (P - k * k * Q) / (1 - k * k)
        r = abs(k * (P - Q) / (1 - k * k))
        assert abs(abs(c + r - P) - k * abs(c + r - Q)) < 1e-12
        ax.circle((c, 0), r, color="muted", width=0.6, dash="dashed")
    ax.segment((0, -1.85), (0, 1.85), color="muted", width=0.6, dash="dashed")
    S = np.tan(np.linspace(0, math.pi / 2, 121)[1:-1])
    for t in ANGLES:
        ax.path([(Q, 0)] + [xy(flow(s, t)) for s in S] + [(P, 0)], color="accent", width=0.9)
        a, b = flow(1.13, t), flow(1.17, t)
        ax.arrow(xy(a), xy(b), color="accent", width=0.9)
    ax.point((P, 0), r=1.9)
    ax.point((Q, 0), r=1.9)
    ax.label((P, 0), "p", pos="right", size="footnotesize")
    ax.label((Q, 0), "q", pos="left", size="footnotesize")
