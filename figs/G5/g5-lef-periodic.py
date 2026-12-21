"""G5, Chapter 12, fig:lef-periodic. The five fixed points of the square of the cat map.

The points x_k = k/5 (1, 2) modulo Z^2, k = 0, ..., 4, on the unit square. The cat map A = [[2, 1], [1, 1]] sends
x_k to x_(4k mod 5), so x_0 is fixed and the pairs {x_1, x_4} and {x_2, x_3} are orbits of period 2; each orbit is
drawn as a two-headed arrow, bent a little so that it does not run through the centre. Each point x_k with
k > 0 is labelled by k. The program
checks A x_k = x_(4k mod 5) modulo Z^2 and that these are all the fixed points of A^2: |det(I - A^2)| = 5.
"""

from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import FULL, figure

A = [[2, 1], [1, 1]]


def act(M, x):
    return tuple((M[i][0] * x[0] + M[i][1] * x[1]) % 1 for i in range(2))


X = [tuple((Fr(k, 5) * c) % 1 for c in (1, 2)) for k in range(5)]
for k in range(5):
    assert act(A, X[k]) == X[(4 * k) % 5]
A2 = [[5, 3], [3, 2]]
assert all(act(A2, x) == x for x in X)
assert abs((1 - A2[0][0]) * (1 - A2[1][1]) - A2[0][1] * A2[1][0]) == 5


def bent(p, q, h):
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    n = np.array([-d[1], d[0]]) / np.linalg.norm(d)
    s = np.linspace(0, 1, 40)[:, None]
    return p + s * d + (4 * h * s * (1 - s)) * n


ALT = ("A unit square with five dots: the corner zero and four points with coordinates in fifths. Two curved "
       "two-headed arrows join the points one fifth, two fifths with four fifths, three fifths, and the points two "
       "fifths, four fifths with three fifths, one fifth: the two orbits of period two.")


@figure("g5-lef-periodic", size=(FULL * 0.5, 2.4), alt=ALT)
def plot(ax):
    ax.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8)
    for x in (0.2, 0.4, 0.6, 0.8):
        ax.segment((x, 0), (x, 1), color="light", width=0.4)
        ax.segment((0, x), (1, x), color="light", width=0.4)
    for (i, j), h in (((1, 4), 0.12), ((2, 3), 0.12)):
        p = 0.06
        P, Q = np.array(X[i], float), np.array(X[j], float)
        d = (Q - P) / np.linalg.norm(Q - P)
        ax.path(bent(P + p * d, Q - p * d, h), color="accent", width=1.0, arrow="<->")
    for k, x in enumerate(X):
        ax.point((float(x[0]), float(x[1])), r=2.1)
    for k, ps in ((1, "left"), (2, "above"), (3, "below"), (4, "right")):
        x = X[k]
        ax.label((float(x[0]), float(x[1])), str(k), pos=ps, size="footnotesize")
    ax.label((0, 0), "0", pos="below left", size="footnotesize")
    ax.view(-0.15, 1.15, -0.15, 1.12)
