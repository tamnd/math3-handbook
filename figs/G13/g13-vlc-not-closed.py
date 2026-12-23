"""G13, Chapter 6, fig:vlc-not-closed. The projection of xy = 1 to the y-axis, over the affine and the projective line.

Right the horizontal coordinate is s = (4/pi) arctan(x), so x = infinity is at s = 2 and at s = -2.
"""

from math import atan, pi, tan

from mhb.figlib import FULL, figure

H, GAP = 1.5, 8.2
LEFT = [(x, 1 / x) for x in (1 / H + (2 - 1 / H) * i / 40 for i in range(41))]
S0 = 4 / pi * atan(1 / H)
RIGHT = [(s, 1 / tan(pi * s / 4)) for s in (S0 + (2 - S0) * i / 40 for i in range(41))]
assert abs(RIGHT[-1][1]) < 1e-9 and LEFT[-1][1] == 0.5
assert abs(RIGHT[0][1] - H) < 1e-9 and abs(LEFT[0][1] - H) < 1e-9

ALT = ("Two pictures of a hyperbola with an arrow to a vertical line. Left, the branches go to the sides, and the vertical line has an "
       "open circle at 0. Right, both branches end at the height 0 in filled points with the label infinity at the two sides, and "
       "the vertical line is complete.")


@figure("g13-vlc-not-closed", size=(FULL, 2.2), alt=ALT)
def not_closed(c):
    for x0, pts, whole in ((0, LEFT, False), (GAP, RIGHT, True)):
        for y in (-H, H):
            c.segment((x0 - 2, y), (x0 + 2, y), color="light", width=0.5)
        for s in (-1, 1):
            c.segment((x0 + 2 * s, -H), (x0 + 2 * s, H), color="light", width=0.5)
        c.segment((x0 - 2, 0), (x0 + 2, 0), color="muted", width=0.6)
        c.segment((x0, -H), (x0, H), color="muted", width=0.6)
        for s in (-1, 1):
            c.curve([(x0 + s * x, s * y) for x, y in pts], color="accent", width=1.4)
        if whole:
            for s in (-1, 1):
                c.point((x0 + 2 * s, 0), color="accent", r=2.6)
            c.label((x0 - 2, 0), "\\infty", pos="left", gap=6, color="accent")
            c.label((x0 + 2, 0), "\\infty", pos="right", gap=6, color="accent")
        x1 = x0 + 4.1
        c.arrow((x0 + 2.75, 0), (x1 - 0.35, 0), color="ink", width=0.8)
        c.segment((x1, -H), (x1, H), color="accent", width=1.8)
        if not whole:
            c.point((x1, 0), color="accent", hollow=True, r=2.8)
        c.label((x1, 0), "0", pos="right", gap=7)
        c.label((x1, -H), "y", pos="below", gap=5)
        c.label((x0, -H), "\\mathbb{P}^1 \\times \\mathbb{A}^1" if whole else "\\mathbb{A}^1 \\times \\mathbb{A}^1", pos="below", gap=5)
