"""S20, Chapter 7, fig:rcs-rectangle (05-rcs-golden.md).

The golden rectangle [0, phi] x [0, 1]. Cut the largest square from it, on the left, then from the rest on the top,
the right and the bottom, in turn, six times. Each rest has the ratio phi : 1 again; the code checks it. The first
square carries the side 1 and the first rest carries the side 1/phi.
"""
from math import sqrt

from mhb.figlib import FULL, figure

PHI = (1 + sqrt(5)) / 2
rect = (0.0, 0.0, PHI, 1.0)
cuts = []
for i in range(6):
    x0, y0, x1, y1 = rect
    w, h = x1 - x0, y1 - y0
    assert abs(max(w, h) / min(w, h) - PHI) < 1e-9
    s = min(w, h)
    side = i % 4
    if side == 0:
        cuts.append((x0, y0, x0 + s, y1)); rect = (x0 + s, y0, x1, y1)
    elif side == 1:
        cuts.append((x0, y1 - s, x1, y1)); rect = (x0, y0, x1, y1 - s)
    elif side == 2:
        cuts.append((x1 - s, y0, x1, y1)); rect = (x0, y0, x1 - s, y1)
    else:
        cuts.append((x0, y0, x1, y0 + s)); rect = (x0, y0 + s, x1, y1)
assert abs((PHI - 1) - 1 / PHI) < 1e-12


@figure("s20-rcs-rectangle", size=(FULL * 0.6, 1.7), alt="A rectangle with the long side phi and the short side 1. A square of side 1 is cut off on the left. The rectangle that stays, with the sides 1 and one over phi, has a square cut off at its top, then the next rest has a square cut off on the right, and so on, in a spiral of smaller and smaller squares.")
def rectangle(c):
    for i, (x0, y0, x1, y1) in enumerate(cuts):
        c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=0.85 - 0.1 * i, edge="ink", width=0.6)
    c.brace((0, 1.05), (PHI, 1.05), r"\phi", size="footnotesize")
    c.brace((-0.05, 0), (-0.05, 1), "1", size="footnotesize")
    c.label((0.5, 0.5), "1", pos="center", size="footnotesize")
    c.brace((PHI, -0.05), (1, -0.05), r"\frac{1}{\phi}", size="footnotesize")
