"""G8, Chapter 7, fig:svar-cut-torus.

(a) The square [-1/2, 1/2]^2 around p = 0 with its boundary, the cut locus of p in R^2/Z^2. The shortest geodesics to a = (1/2, 0.2) are
the segments to (1/2, 0.2) and (-1/2, 0.2), those to the corner q are the four half diagonals. (b) The cut distance
1/(2 max(|cos t|, |sin t|)) in the direction t.

The program checks these numbers of shortest geodesics with the 25 nearest lattice translates, and the cut distance in 144 directions
by bisection.
"""

import math

import numpy as np

from g8rcurkit import Plot
from mhb.figlib import figure
from mhb.figlib.tikz import tint

LATTICE = [(i, j) for i in range(-2, 3) for j in range(-2, 3)]


def ways(x, y):
    """The distance from 0 to (x, y) on the torus, and the number of the shortest geodesics."""
    d = sorted(math.hypot(x + i, y + j) for i, j in LATTICE)
    return d[0], sum(1 for v in d if v < d[0] + 1e-9)


def cut(t):
    return 1 / (2 * max(abs(math.cos(t)), abs(math.sin(t))))


assert ways(0.5, 0.2)[1] == 2 and ways(0.5, 0.5)[1] == 4 and ways(0.3, 0.2)[1] == 1
for k in range(144):
    t, lo, hi = 2 * math.pi * k / 144, 0.1, 0.8
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ways(m * math.cos(t), m * math.sin(t))[0] > m - 1e-12 else (lo, m)
    assert abs(lo - cut(t)) < 1e-9
ALT = ("On the left a square with a point in its middle. Two lines go to points at the same height on the left and right side, four "
       "dashed lines go to the corners. On the right a curve over a full turn with four equal low points and four equal sharp peaks.")


@figure("g8-svar-cut-torus", size=(5.05, 2.4), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def picture(a, b):
    sq = [(-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5)]
    a.path(sq, color=None, closed=True, fill=tint("light", 0.5))
    for x, y in sq:
        a.path([(0, 0), (x, y)], color="series2", width=0.9, dash="dashed")
    for x in (-0.5, 0.5):
        a.path([(0, 0), (x, 0.2)], color="series1", width=1.2)
    a.path(sq, color="ink", width=1.8, closed=True)
    e = 0.045
    for y in (-0.5, 0.5):
        a.path([(-0.02 - e, y + e), (0.02, y), (-0.02 - e, y - e)], color="ink", width=0.9)
    for x in (-0.5, 0.5):
        for d in (0.0, 0.05):
            a.path([(x - e, -0.17 - e + d), (x, -0.13 + d), (x + e, -0.17 - e + d)], color="ink", width=0.9)
        a.point((x, 0.2), "a", pos="right" if x > 0 else "left", r=1.7)
    for x, y in sq:
        a.point((x, y), "q", pos=("above" if y > 0 else "below") + (" right" if x > 0 else " left"), r=1.7)
    a.point((0, 0), "p", pos="below", r=1.7)
    p = Plot(b, (0, 2 * math.pi), (0.3, 0.8), ylabel="c", W=3.0, H=2.1,
             xticks=[(math.pi / 2, r"\frac{\pi}{2}"), (math.pi, r"\pi"), (3 * math.pi / 2, r"\frac{3\pi}{2}"), (2 * math.pi, r"2\pi")],
             yticks=[(0.5, r"\tfrac12"), (math.sqrt(0.5), "0.707")])
    p.path([(0, 0.5), (2 * math.pi, 0.5)], color="muted", width=0.4, dash="dashed")
    p.path([(0, math.sqrt(0.5)), (2 * math.pi, math.sqrt(0.5))], color="muted", width=0.4, dash="dashed")
    peaks = [0] + [(2 * k + 1) * math.pi / 4 for k in range(4)] + [2 * math.pi]
    for t0, t1 in zip(peaks[:-1], peaks[1:]):
        p.path([(t, cut(t)) for t in np.linspace(t0, t1, 41)], color="series1", width=1.3)
