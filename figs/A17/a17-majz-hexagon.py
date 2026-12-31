"""A17, Chapter 3, fig:majz-hexagon. The lists majorized by y = (3, 1, 0) form a hexagon.

The six permutations of y lie in the plane x_1 + x_2 + x_3 = 4. The program views this plane from the direction
(1, 1, 1) with the orthonormal basis u = (1, -1, 0)/sqrt 2 and v = (1, 1, -2)/sqrt 6, and draws the hull of the six
points. The method: the program checks that the hull has six corners, that a point of the plane is in it exactly
when its partial sums are at most 3 and 4 (on a grid of points), that (2, 1, 1) and the center (4/3, 4/3, 4/3) are
in it, and that (3, 3/2, -1/2) is not.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

Y = (3, 1, 0)
PERMS = sorted(set(itertools.permutations(Y)))
U = np.array([1, -1, 0]) / np.sqrt(2)
V = np.array([1, 1, -2]) / np.sqrt(6)


def flat(p):
    p = np.asarray(p, float)
    return np.array([p @ U, p @ V])


def majorized(p):
    s = np.sort(p)[::-1]
    return abs(s.sum() - 4) < 1e-9 and s[0] <= 3 + 1e-9 and s[0] + s[1] <= 4 + 1e-9


PTS = {p: flat(p) for p in PERMS}
CEN = flat((4 / 3, 4 / 3, 4 / 3))
ORDER = sorted(PERMS, key=lambda p: np.arctan2(*(PTS[p] - CEN)[::-1]))
HEX = [PTS[p] for p in ORDER]
assert len(HEX) == 6


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def inside(q):
    """q is in the convex polygon HEX, whose corners go counterclockwise."""
    return all(cross(HEX[(i + 1) % 6] - HEX[i], q - HEX[i]) >= -1e-9 for i in range(6))


for a in np.linspace(-1, 4, 26):
    for b in np.linspace(-1, 4, 26):
        p = np.array([a, b, 4 - a - b])
        assert inside(flat(p)) == majorized(p), p
IN, OUT = (2, 1, 1), (3, 1.5, -0.5)
assert inside(flat(IN)) and inside(CEN) and not inside(flat(OUT))
LAB = {p: "(" + ", ".join(map(str, p)) + ")" for p in PERMS}

ALT = ("A hexagon in the plane with six corners labeled by the permutations of (3, 1, 0): (3, 1, 0), (3, 0, 1), "
       "(1, 3, 0), (0, 3, 1), (1, 0, 3) and (0, 1, 3). The hexagon is shaded. A hollow dot marks its center, the even "
       "list (4/3, 4/3, 4/3). A dot inside marks (2, 1, 1), and a dot outside, beyond the corner (3, 1, 0) on the line "
       "of the edge from (3, 0, 1) to (3, 1, 0), marks (3, 3/2, -1/2).")


@figure("a17-majz-hexagon", size=(FULL, 2.6), alt=ALT)
def hexagon(cv):
    cv.region(HEX, color="accent", k=0.85, edge="ink")
    for p in PERMS:
        q = PTS[p]
        d = q - CEN
        cv.point(q, LAB[p], pos=float(np.degrees(np.arctan2(d[1], d[0]))), size="footnotesize")
    cv.point(CEN, r"(\tfrac43, \tfrac43, \tfrac43)", pos="below", hollow=True, size="footnotesize")
    cv.point(flat(IN), r"(2, 1, 1)", pos="above", color="accent", size="footnotesize")
    cv.point(flat(OUT), r"(3, \tfrac32, -\tfrac12)", pos="right", color="accent", size="footnotesize")
