"""G4, Chapter 12, fig:lgp-dense-subgroup.

Two one-parameter subgroups of the torus T^2, drawn on the torus of revolution with the radii 2 and 0.75, where the
point (e^{iu}, e^{iv}) sits at the angle u around the axis and v around the tube. (a) The slope 2/3: the curve
(e^{3it}, e^{2it}) for t in [0, 2 pi], which closes up. (b) The slope sqrt 2: the curve (e^{it}, e^{i sqrt2 t}) for
t in [0, 40]. The torus is drawn faint, and the curves are drawn on the torus of the tube
radius 0.8, just outside it, so that the faces in front of them cover the hidden parts.

The program checks that the curve of (a) is closed at t = 2 pi and not before (its first return to (1, 1) is at
t = 2 pi), and that the curve of (b) never returns: at the times t = 2 pi k, k = 1, ..., 6, when the first factor is
1, the second factor stays at distance at least 0.1 from 1.
"""

import math

import numpy as np

from g4kit import Scene, grid, torus
from mhb.figlib import FULL, figure

TOR = grid(torus, 0, 2 * math.pi, 0, 2 * math.pi, 32, 12)
TA = np.linspace(0, 2 * math.pi, 361)
CA = np.array([torus(3 * t, 2 * t, b=0.8) for t in TA])
assert np.allclose(CA[0], CA[-1])
for t in np.linspace(0.05, 2 * math.pi - 0.05, 400):
    assert abs(np.exp(3j * t) - 1) + abs(np.exp(2j * t) - 1) > 1e-3
TB = np.linspace(0, 40, 961)
CB = np.array([torus(t, math.sqrt(2) * t, b=0.8) for t in TB])
for k in range(1, 7):
    assert abs(np.exp(1j * math.sqrt(2) * 2 * math.pi * k) - 1) > 0.1
ALT = ("Two panels, each a faint torus with a curve wound on it. On the left, the curve winds three times around "
       "the torus and twice around the tube, and closes up. On the right, the curve winds again and again without "
       "closing, and its strands begin to cover the torus.")


def chunks(s, pts, k=5, **style):
    """The curve in pieces of k segments, each in its place in the depth order."""
    for i in range(0, len(pts) - 1, k):
        piece = pts[i:i + k + 1]
        s.items.append((s.depth(piece.mean(axis=0)) + 0.12, "path", (list(piece), style)))


@figure("g4-lgp-dense-subgroup", size=(FULL, 2.0), panels=2, view=(-60, 40), share=True, alt=ALT)
def dense(a, b):
    for ax, curve, col in ((a, CA, "series1"), (b, CB, "series2")):
        s = Scene(ax)
        s.surface(TOR, color="muted", edge="light", width=0.1, k=(0.86, 0.96))
        chunks(s, curve, color=col, width=0.8)
        s.draw()
