"""G2, Chapter 8, fig:rpp-opening. A tiled floor in perspective.

The eye is at height 1 above the floor y = -1 and looks along the z axis; the picture plane is z = 1. A floor point
(X, -1, Z) goes to the picture point (X/Z, -1/Z). The lines X = k of the floor go to lines through V = (0, 0), and the
diagonals X - Z = c go to lines through W = (1, 0). Both points lie on the horizon v = 0, the image of the points at
infinity of the floor. The program checks that the images of each family meet at its vanishing point.
"""

from mhb.figlib import figure

S = 2.0          # the scale of the picture


def img(X, Z):
    return (S * X / Z, -S / Z)


Z0, Z1, ZF = 1.5, 9.5, 400.0
for k in range(-3, 4):
    p, q = img(k, Z0), img(k, ZF)
    assert abs(q[0]) < S * 3 / ZF + 1e-12 and abs(q[1]) < S / ZF + 1e-12
# the diagonal X - Z = c tends to (S, 0)
c = -4.5
q = img(ZF + c, ZF)
assert abs(q[0] - S) < 0.03 and abs(q[1]) < 0.01

ALT = ("A square grid of floor tiles drawn in perspective. The lines of the grid that run away from the viewer "
       "converge to a point V on a horizontal line, the horizon. A diagonal of the tiles, drawn in colour, runs to "
       "another point W of the horizon to the right of V. The rows of tiles get closer together toward the horizon.")


@figure("g2-rpp-opening", size=(4.6, 2.0), alt=ALT)
def opening(c):
    for k in range(-3, 4):
        c.segment(img(k, Z0), img(k, Z1), color="ink", width=0.6)
        c.helper(img(k, Z1), (0.0, 0.0))
    for j in range(0, 9):
        z = Z0 + j
        c.segment(img(-3, z), img(3, z), color="ink", width=0.6)
    c.segment((-3.4, 0.0), (S + 0.6, 0.0), color="muted", width=0.8)
    c.text((-3.4, 0.0), "horizon", pos="above right")
    # the diagonal of tiles through (-3, 1.5) and (3, 7.5)
    c.segment(img(-3, Z0), img(3, Z0 + 6), color="accent", width=1.2)
    c.helper(img(3, Z0 + 6), (S, 0.0))
    c.point((0.0, 0.0), "V", pos="above")
    c.point((S, 0.0), "W", pos="above", color="accent")
