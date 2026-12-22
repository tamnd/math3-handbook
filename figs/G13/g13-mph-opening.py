"""G13, Chapter 5, fig:mph-opening. The map (x, y) -> (x, xy) on horizontal lines and on the line x = 0.

The line y = c goes to the line v = cu. Both pictures show the square with the half side R, and the images are cut there.
"""

from mhb.figlib import FULL, figure

R, GAP = 2.0, 6.4
LINES = [c / 2 for c in range(-4, 5)]
f = lambda x, y: (x, x * y)
assert all(f(x, c)[1] == c * x for c in LINES for x in (-2, -1, 0, 0.5, 2))
assert all(f(0, y) == (0, 0) for y in LINES)

ALT = ("Left, a square with nine horizontal lines and the vertical line x = 0, drawn thick. An arrow leads to the right picture. "
       "There the nine lines have become lines through the origin with different slopes. The origin is a filled dot, and the "
       "vertical axis is dashed and carries open circles, because its points except the origin are not in the image.")


@figure("g13-mph-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    for y in LINES:
        c.segment((-R, y), (R, y), color="muted", width=0.7)
        x = min(R, R / abs(y)) if y else R
        c.segment((GAP - x, -x * y), (GAP + x, x * y), color="muted", width=0.7)
    c.segment((0, -R - 0.25), (0, R + 0.25), color="accent", width=1.6)
    c.segment((GAP, -R - 0.25), (GAP, R + 0.25), color="muted", width=0.6, dash="dashed")
    for y in (-1.7, -1.15, -0.6, 0.6, 1.15, 1.7):
        c.point((GAP, y), color="ink", hollow=True, r=2.4)
    c.point((GAP, 0), color="accent", r=2.8)
    c.arrow((R + 0.6, 0), (GAP - R - 0.6, 0), color="ink", width=0.8)
    c.label((GAP / 2, 0), "f", pos="above", gap=4)
    c.label((0, R + 0.25), "x = 0", pos="above", gap=4, color="accent")
    c.label((GAP, R + 0.25), "u = 0", pos="above", gap=4)
    c.label((0, -R - 0.25), "(x, y)", pos="below", gap=5)
    c.label((GAP, -R - 0.25), "(x, xy)", pos="below", gap=5)
