"""C17, Chapter 12, fig:pfol-tropical. The tropical central path of LW_3, projected to the plane (x_5, x_6).

Allamigeon, Benchimol, Gaubert and Joswig (2018, Proposition 20) give the tropical central path of their linear
programs LW_r by the recursion x_1 = min(lambda, 2), x_2 = 1, x_{2j+1} = 1 + min(x_{2j-1}, x_{2j}) and
x_{2j+2} = (1 - 1/2^j) + max(x_{2j-1}, x_{2j}). For r = 3 the projection to (x_5, x_6) is a staircase with
2^(r-1) = 4 segments, with corners at lambda = 1/2, 1 and 3/2 and the end at lambda = 2. The program evaluates the recursion on a fine
grid, checks these points, and counts the changes of direction.
"""

from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import figure


def tropical(lam, r=3):
    x = [min(lam, 2), 1]
    for j in range(1, r):
        a, b = x[2 * j - 2], x[2 * j - 1]
        x += [1 + min(a, b), (1 - Fr(1, 2**j)) + max(a, b)]
    return x


CORNERS = {Fr(1, 2): (Fr(5, 2), Fr(9, 4)), Fr(1): (Fr(5, 2), Fr(11, 4)), Fr(3, 2): (Fr(3), Fr(11, 4)),
           Fr(2): (Fr(3), Fr(13, 4))}
for lam, p in CORNERS.items():
    assert tuple(tropical(lam)[4:6]) == p
assert tropical(Fr(-1, 2))[4:6] == [Fr(3, 2), Fr(9, 4)] and tropical(Fr(5))[4:6] == [Fr(3), Fr(13, 4)]

LAMS = [Fr(k, 64) for k in range(-32, 129)]
PTS = [tuple(tropical(lam)[4:6]) for lam in LAMS]
moves = []                                      # the direction of each step of the grid: 0 = right, 1 = up
for p, q in zip(PTS, PTS[1:]):
    dx, dy = q[0] - p[0], q[1] - p[1]
    assert dx >= 0 and dy >= 0 and dx * dy == 0
    if dx or dy:
        k = 0 if dx else 1
        if not moves or moves[-1] != k:
            moves.append(k)
assert moves == [0, 1, 0, 1]                    # four segments, 2^(r-1) for r = 3

ALT = ("Axes x_5 and x_6. A staircase of four segments: a horizontal segment that comes from the left at height "
       "9/4, then a vertical one up to 11/4, a horizontal one to x_5 = 3, and a vertical one up to 13/4, where it "
       "stops. Dots mark the corners at lambda = 1/2, 1 and 3/2 and the end at lambda = 2.")


@figure("c17-pfol-tropical", size=(3.4, 2.4), alt=ALT)
def tropical_path(a):
    a.view(1.25, 3.55, 1.95, 3.5)
    a.axes(1.35, 3.4, 2.0, 3.4, xlabel="x_5", ylabel="x_6", xticks=(2, 3), yticks=(2.5, 3), origin=(1.35, 2.0), zero="", over=0.1)
    pts = [(float(x), float(y)) for x, y in PTS]
    a.path(pts, color="ink", width=1.4)
    labels = {Fr(1, 2): ("λ = 1/2", "below right"), Fr(1): ("λ = 1", "left"), Fr(3, 2): ("λ = 3/2", "below right"),
              Fr(2): ("λ = 2", "left")}
    for lam, (text, pos) in labels.items():
        x, y = CORNERS[lam]
        a.point((float(x), float(y)), text, pos=pos, size="small")
    assert np.isclose(pts[0][0], 1.5)
