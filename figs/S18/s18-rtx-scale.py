"""S18, Chapter 2, fig:rtx-scale (03-rtx-root-rules.md).

(a) A cube with the edge s = 1 and the volume V. (b) The cube with the edge 2s, cut into 2 x 2 x 2 = 8 copies of
the first cube, so its volume is 8V and its edge is the cube root of 8V, which is 2 times the cube root of V.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s18_rtx import cube  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

S = 1.0
assert (2 * S) ** 3 == 8 * S ** 3 and abs((8 * S ** 3) ** (1 / 3) - 2 * S) < 1e-12


@figure("s18-rtx-scale", size=(FULL, 2.2), panels=2, share=True, aspect="equal", alt="Left: a cube with edge s and volume V. Right: a cube with edge 2s, divided into eight copies of the small cube, so its volume is 8V.")
def scale(a, b):
    cube(a, 0, 0, S)
    a.label((S / 2, S / 2), "V", pos="center")
    a.label((S / 2, 0), "s", pos="below")
    a.view(-0.4, 2.0, -0.4, 2.4)
    a.caption = "edge $s$, volume $V$"
    cube(b, 0, 0, 2 * S, grid=2)
    b.label((S, 0), "2s", pos="below")
    b.view(-0.4, 2.9, -0.4, 2.8)
    b.caption = "edge $2s$, volume $8V$"
