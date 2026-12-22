"""A1, Chapter 7, fig:singular-flat. A singular matrix flattens the unit cube into a hexagon in a plane.

A = [[1, 0, 1], [0, 1, 1], [0, 1, 1]], whose third column is the sum of the first two, so det A = 0. (a) The unit
cube. (b) Its image: the eight corners go to the sums of the columns, which lie in the plane y = z through the
columns; their hull there is a hexagon with area 3 * sqrt(2), and the volume is 0. The method: the program computes
det A = 0 by the six-term formula, the images of the corners, checks that they satisfy y = z, finds the hexagon
as the convex hull of the images in coordinates of that plane, and draws it with the three columns.
"""

import itertools

import numpy as np
from c7kit import box

from mhb.figlib import FULL, figure

A = np.array([[1, 0, 1], [0, 1, 1], [0, 1, 1]])
DET = sum((-1) ** sum(s[i] > s[j] for i in range(3) for j in range(i + 1, 3)) * A[0, s[0]] * A[1, s[1]] * A[2, s[2]]
          for s in itertools.permutations(range(3)))
assert DET == 0 and (A[:, 2] == A[:, 0] + A[:, 1]).all()
CORNERS = [np.array(k) for k in itertools.product((0, 1), repeat=3)]
IMAGES = [A @ k for k in CORNERS]
assert all(p[1] == p[2] for p in IMAGES)                  # all in the plane y = z


def hull(pts):
    """The convex hull of points of the plane y = z, in the order round it (in the coordinates x, y)."""
    pts = sorted({(int(p[0]), int(p[1])) for p in pts})

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return [np.array([x, y, y], float) for x, y in lower[:-1] + upper[:-1]]


HEX = hull(IMAGES)
assert len(HEX) == 6
AREA = 0.5 * np.linalg.norm(sum(np.cross(HEX[i], HEX[(i + 1) % 6]) for i in range(6)))
assert abs(AREA - 3 * np.sqrt(2)) < 1e-12
VIEW = (-58, 18)


ALT = ("(a) A wire cube on arrows e1, e2, e3, its bottom face shaded and hidden edges dotted. (b) A long shaded "
       "hexagon with the arrows A e1, A e2 and A e3 lying in it from one corner, A e3 the longest, along the "
       "middle.")


@figure("a1-singular-flat", size=(FULL, 2.4), panels=2, view=VIEW, alt=ALT)
def singular(a, b):
    O = np.zeros(3)
    E = np.eye(3)
    a.polygon3([O, E[0], E[0] + E[1], E[1]], k=0.85, opacity=0.85, edge=None)
    box(a, E[0], E[1], E[2], VIEW)
    for k, name, where in [(0, "e_1", "below"), (1, "e_2", "above right"), (2, "e_3", "left")]:
        a.arrow3(O, E[k], label=rf"\mathbf{{{name[0]}}}_{name[2]}", pos=where)
    b.polygon3(HEX, k=0.8, opacity=0.85, edge="accent", width=0.8)
    for k, where in [(0, "below"), (1, "right"), (2, "above left")]:
        b.arrow3(O, A[:, k], label=rf"A\mathbf{{e}}_{k + 1}", pos=where)
    a.caption = "the unit cube, volume 1"
    b.caption = "its image, a flat hexagon"
