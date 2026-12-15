"""S6, Chapter 11, fig:lgraph-game. The game "The bath": a graph of the depth of the water in Mia's bath over 18
minutes, in six pieces A to F. A: the tap runs, the water rises to 20 cm. B: the tap is off, the depth stays. C: Mia
gets in, the water jumps to 28 cm. D: she sits still. E: she gets out, back to 20 cm. F: the plug is out, the bath
empties.

Method: the corners of the graph are (minute, cm) pairs; frame() has a mark every 2 minutes, so minute t is at X(t/2).
The letters sit at the middle of each piece. Asserts check the story: two flat pieces, and E undoes C.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid  # noqa: E402
from s6_lgraph import frame  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

CORNERS = [(0, 0), (6, 20), (8, 20), (9, 28), (13, 28), (14, 20), (18, 0)]
NAMES = "ABCDEF"
assert CORNERS[1][1] == CORNERS[2][1] and CORNERS[3][1] == CORNERS[4][1]
assert CORNERS[3][1] - CORNERS[2][1] == CORNERS[4][1] - CORNERS[5][1]
OFFSET = [(-0.25, 0.2), (0, 0.22), (-0.25, 0), (0, 0.22), (0.25, 0), (0.25, 0.15)]


@figure("s6-lgraph-game", size=(WIDE, 2.8), alt="A graph of the depth of water in a bath over 18 minutes in six pieces: A rises to 20, B is flat, C jumps up to 28, D is flat, E drops to 20, F falls to 0.")
def game(c):
    kid(c, "normalsize")
    X, Y = frame(c, [str(2 * k) for k in range(10)], 0, 30, 5, label_every=1, w=6.4, h=2.5, xname="time in minutes",
                 yname="depth in cm")
    pts = [(X(F(t, 2)), Y(d)) for t, d in CORNERS]
    c.path(pts, color="accent", width=1.6)
    for k, name in enumerate(NAMES):
        mx = (pts[k][0] + pts[k + 1][0]) / 2 + OFFSET[k][0]
        my = (pts[k][1] + pts[k + 1][1]) / 2 + OFFSET[k][1]
        c.label((mx, my), r"\mathrm{" + name + "}", pos="center", size="normalsize")
