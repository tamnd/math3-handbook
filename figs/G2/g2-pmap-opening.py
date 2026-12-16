"""G2, Chapter 9, fig:pmap-opening. A photographed floor and its rectified image.

A floor of 4 by 3 square tiles is seen in perspective: the right panel is the floor, the left panel its photograph.
The projective map H from the floor to the photograph is the one that sends the four corners of the floor to the four
corners seen in the photograph (thm:pmap-frame). The program builds H from the four pairs of points as Section 9.7 does,
checks the four corners, and checks that H maps the lines of the grid to lines.
"""

import numpy as np

from mhb.figlib import figure

W, HT = 4, 3
FLOOR = [np.array(p, float) for p in ((0, 0), (W, 0), (W, HT), (0, HT))]
PHOTO = [np.array(p, float) for p in ((0.0, 0.0), (4.2, 0.3), (3.0, 2.3), (0.6, 2.0))]


def h(p):
    return np.array([p[0], p[1], 1.0])


def from_frame(q):
    """The matrix with columns a q0, b q1, c q2, where q3 = a q0 + b q1 + c q2."""
    m = np.column_stack([h(x) for x in q[:3]])
    a = np.linalg.solve(m, h(q[3]))
    return m * a


H = from_frame(PHOTO) @ np.linalg.inv(from_frame(FLOOR))


def photo(p):
    v = H @ h(p)
    return v[:2] / v[2]


for p, q in zip(FLOOR, PHOTO):
    assert np.allclose(photo(p), q)
for k in range(W + 1):
    a, b, m = photo((k, 0)), photo((k, HT)), photo((k, 1.3))
    u, v = b - a, m - a
    assert abs(u[0] * v[1] - u[1] * v[0]) < 1e-9

ALT = ("Two panels. On the left, a four-sided figure that is not a rectangle, the photograph of a floor, divided by "
       "lines into 4 by 3 tiles of unequal size that shrink toward the far edge. On the right, the same floor as a "
       "rectangle of 4 by 3 equal square tiles. One tile is shaded in both panels.")


@figure("g2-pmap-opening", size=(4.6, 1.9), panels=2, alt=ALT)
def opening(a, b):
    tile = [(1, 1), (2, 1), (2, 2), (1, 2)]
    a.region([photo(p) for p in tile], color="accent")
    b.region(tile, color="accent")
    for k in range(W + 1):
        a.segment(photo((k, 0)), photo((k, HT)), width=0.6)
        b.segment((k, 0), (k, HT), width=0.6)
    for j in range(HT + 1):
        a.segment(photo((0, j)), photo((W, j)), width=0.6)
        b.segment((0, j), (W, j), width=0.6)
    a.text((2.1, -0.45), "photograph")
    b.text((2.0, -0.45), "floor")
