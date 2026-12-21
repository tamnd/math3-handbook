"""G4, Chapter 3, fig:sie-opening.

Three panels. (a) The figure eight beta(t) = (sin 2t, sin t) for t in (-pi, pi). Both ends of the interval run into
the origin, which is also beta(0), so the curve has no gap but the map is one to one. (b) The line
t -> (t, sqrt(2) t) on the torus, drawn in the unit square with opposite sides glued, for t in [0, 10]. (c) Fibres of
the Hopf map S^3 -> S^2 projected to R^3 by stereographic projection: the fibres over six points of the circle of
latitude 30 degrees north, the
unit circle over the north pole and the z-axis over the south pole.

The program checks that beta is one to one on a fine sample with the ends cut off, that the speed of beta never
vanishes, and that two fibres of the Hopf map link once (by the Gauss linking integral).
"""

import math

import numpy as np

from g4kit import Scene, hopf_fibre, linking, sphere
from mhb.figlib import FULL, figure

T = np.linspace(-math.pi + 1e-3, math.pi - 1e-3, 801)
B = np.array([(math.sin(2 * t), math.sin(t)) for t in T])
D = np.array([np.linalg.norm(B[i] - B[j]) for i in range(0, 801, 40) for j in range(0, 801, 40) if i != j])
assert D.min() > 1e-3
assert min(math.hypot(2 * math.cos(2 * t), math.cos(t)) for t in T) > 0.69

R2 = math.sqrt(2)
EQ = [sphere(a + 0.35, math.radians(30)) for a in np.linspace(0, 2 * math.pi, 6, endpoint=False)]
FIB = [hopf_fibre(q) for q in EQ]
assert abs(abs(linking(FIB[0], FIB[1])) - 1) < 1e-3
NORTH = hopf_fibre(np.array([0.0, 0.0, 1.0]))
SOUTH = [np.array([0, 0, -1.9]), np.array([0, 0, 1.9])]


def dense(t1, n=4000):
    """The pieces of t -> (t, sqrt 2 t) mod 1 for t in [0, t1]."""
    out, run = [], []
    prev = None
    for t in np.linspace(0, t1, n):
        p = np.array([t % 1.0, (R2 * t) % 1.0])
        if prev is not None and np.linalg.norm(p - prev) > 0.5:
            out.append(run)
            run = []
        run.append(p)
        prev = p
    out.append(run)
    return [r for r in out if len(r) > 1]


ALT = ("Three panels. On the left, a figure eight curve whose two ends run into its crossing point. In the middle, a "
       "unit square crossed by many parallel segments of one slope, the pieces of one line wound around a torus. On "
       "the right, six linked circles on a torus around a horizontal unit circle, with a vertical axis through the middle.")


@figure("g4-sie-opening", size=(FULL, 2.0), panels=3, view=(-60, 32), share=False, alt=ALT)
def opening(a, b, c):
    a.curve(B, color="series1")
    a.point((0, 0), hollow=False)
    a.label((0, 0), r"\beta(0)", pos="right", size="footnotesize", gap=6, halo=True)
    sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
    b.path(sq, color="muted", width=0.5, closed=True)
    for r in dense(10):
        b.path(r, color="series1", width=0.6)
    s = Scene(c)
    for i, f in enumerate(FIB):
        s.curve(f, color="series4" if i % 2 else "series3", width=0.8)
    s.curve(NORTH, color="series1", width=1.1, bias=0.1)
    s.curve(SOUTH, color="series2", width=1.1, bias=0.1)
    s.draw()
