"""G16, Chapter 8, fig:cntc-planes. The planes of dz - p dq at points of the plane z = 0.

The axes are q, p and z, in this order. The program asserts that both edges of each patch are in the kernel of the
form, and that the slope in the direction of q is p.
"""

import numpy as np

from mhb.figlib import figure

QS, PS, HALF = np.arange(5) * 0.7, (-1.4, -0.7, 0.0, 0.7, 1.4), 0.24
patches = []
for p in PS:
    u, v = HALF * np.array([1, 0, p]) / np.hypot(1, p), HALF * np.array([0.0, 1, 0])
    for w in (u, v):
        assert abs(w[2] - p * w[0]) < 1e-12
    assert np.isclose(u[2] / u[0], p)
    for q in QS:
        c = np.array([q, p, 0])
        patches.append((p, [c + u + v, c - u + v, c - u - v, c + u - v]))

ALT = ("Small tilted squares in five rows over a horizontal plane with the axes q and p. In the front row they fall "
       "steeply to the right, in the middle row they are horizontal, and in the back row they rise steeply to the "
       "right. In each row all squares are parallel.")


@figure("g16-cntc-planes", size=(4.6, 2.5), view=(-68, 24), target=(1.4, 0, 0), alt=ALT)
def draw(c):
    for y in PS:
        c.segment3((-0.45, y, 0), (3.25, y, 0), color="light", width=0.5)
    for x in QS:
        c.segment3((x, -1.75, 0), (x, 1.75, 0), color="light", width=0.5)
    for p, pts in patches:
        c.polygon3(pts, fill="series1" if p else "series2", k=0.62, opacity=0.85, edge="ink", width=0.5)
    o = np.array([-0.45, -1.75, 0])
    c.arrow3(o, o + (4.1, 0, 0), color="ink", width=0.8, label="q", pos="right")
    c.arrow3(o, o + (0, 3.9, 0), color="ink", width=0.8, label="p", pos="above")
    c.arrow3(o, o + (0, 0, 0.9), color="ink", width=0.8, label="z", pos="above")
