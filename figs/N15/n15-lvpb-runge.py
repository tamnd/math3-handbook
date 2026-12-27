"""N15, Chapter 6, fig:lvpb-runge. A pole that moves to 0 past an arc, and a pole that cannot reach 0 past a circle.

The program checks that no disc meets the compact set and that each new center lies in the disc before it.
"""

import numpy as np

from mhb.figlib import WIDE, figure

ALPHA = 3 * np.pi / 4
CHAIN = (-1.9, -1.1, -0.5, 0.0)
OUTER = (-1.9, -1.25, -1.07)
t = np.linspace(-ALPHA, ALPHA, 2001)
ARC = np.column_stack([np.cos(t), np.sin(t)])


def far(a):
    return np.min(np.hypot(ARC[:, 0] - a, ARC[:, 1]))


RAD = [far(a) for a in CHAIN]
assert all(abs(q - p) < r for p, q, r in zip(CHAIN, CHAIN[1:], RAD))
assert np.isclose(RAD[0], np.hypot(1.9 - np.sqrt(0.5), np.sqrt(0.5)))
ROUT = [abs(a) - 1 for a in OUTER]
assert all(abs(q - p) < r for p, q, r in zip(OUTER, OUTER[1:], ROUT)) and max(OUTER) < -1

ALT = ("Two pictures of the plane. Left: a thick arc of the unit circle that is open on the left. A chain of three "
       "discs comes from the left through the opening. Each disc has its center in the disc before it, and the point "
       "0 lies in the last disc. Right: the full circle. The discs of a chain from the left become smaller and "
       "smaller and stay outside. The point 0 is inside the circle.")


@figure("n15-lvpb-runge", size=(WIDE * 1.1, 2.1), panels=2, alt=ALT)
def runge(a, b):
    for c, cs, rs in ((a, CHAIN[:3], RAD), (b, OUTER, ROUT)):
        c.view(-3.4, 1.35, -1.5, 1.5)
        for p, r in zip(cs, rs):
            c.circle((p, 0), r, color="accent", width=0.8, fill="accent!12" if c is b else None)
        for p in cs:
            c.point((p, 0), color="accent", r=1.6)
        c.point((0, 0), r=2.0)
        c.label((0, 0), "0", pos="below right", size="footnotesize")
    a.path(ARC[::20], color="ink", width=2.2)
    b.circle((0, 0), 1, color="ink", width=2.2)
    a.label((np.cos(0.6), np.sin(0.6)), "K", pos="above right", size="footnotesize", gap=4)
    b.label((np.cos(0.6), np.sin(0.6)), "K", pos="above right", size="footnotesize", gap=4)
    a.caption, b.caption = "an arc", "a circle"
