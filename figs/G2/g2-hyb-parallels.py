"""G2, Chapter 10, fig:hyb-parallels. Many lines through a point miss a line.

The plane is drawn by central projection into the unit disc, where lines are chords. The line L has the unit normal
m = (0, cosh 0.9, sinh 0.9), so it is the chord x2/x3 = tanh 0.9 above the centre. The point
p = e3 is the centre. The two chords from p to the ends of L are the limiting parallels; the chords between them
are ultraparallel to L. The program checks that the distance from p to L is 0.9 with sinh d = |<p, m>|, and that
each drawn chord through p either meets L in the disc or not, as it is coloured.
"""

import numpy as np

from mhb.figlib import figure

D = 0.9
M = np.array([0.0, np.cosh(D), np.sinh(D)])  # <x, m> = cosh(D) x2 - sinh(D) x3
assert abs(M[0] ** 2 + M[1] ** 2 - M[2] ** 2 - 1) < 1e-12
assert abs(np.arcsinh(abs(-M[2])) - D) < 1e-12  # <e3, m> = -m3
H = np.tanh(D)
W = np.sqrt(1 - H * H)
ENDS = [(-W, H), (W, H)]
PI = np.arctan2(W, H)  # the angle at the centre between the perpendicular and a limiting parallel
assert abs(np.sin(PI) - 1 / np.cosh(D)) < 1e-12


def chord(phi):
    d = np.array([np.cos(phi), np.sin(phi)])
    return d, -d


ALT = ("A disc. A horizontal chord L runs across the upper part. The centre p is joined to the foot of the "
       "perpendicular on L. Two chords through p, in colour, end at the two ends of L on the circle: the limiting "
       "parallels. Between them, three more chords through p cross the disc without meeting L.")


@figure("g2-hyb-parallels", size=(2.8, 2.8), alt=ALT)
def parallels(c):
    c.circle((0, 0), 1.0, color="ink", width=0.8)
    c.segment(ENDS[0], ENDS[1], color="ink", width=1.2)
    c.label(ENDS[1], "L", pos="above right")
    for e in ENDS:
        c.segment((-e[0], -e[1]), e, color="accent", width=1.1)
    lim = np.pi / 2 - PI  # the slope angle of the right limiting parallel
    for k in (1, 2, 3):
        phi = -lim + k * 2 * lim / 4
        p, q = chord(phi)
        # an ultraparallel chord: its far end is below L on the circle
        assert p[1] < H
        c.segment(q, p, color="muted", width=0.8)
    c.helper((0, 0), (0, H))
    c.right_angle((0, H), (0, 0), ENDS[1])
    c.angle((0, 0), ENDS[1], (0, H), r"\Pi", r=14)
    c.point((0, 0), r"p", pos="below")
    c.label((0, H / 2), "d", pos="left")
