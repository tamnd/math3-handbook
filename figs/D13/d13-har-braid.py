"""D13, Chapter 12, fig:har-braid. Left: the braid arrangement B_3 drawn in the plane U = {x_1 + x_2 + x_3 = 0} of
R^3, in an orthonormal basis of U. The three lines x_i = x_j cut U into 6 pieces, one for each order of x_1, x_2, x_3.
Right: for n = 4 the space U = {x_1 + ... + x_4 = 0} has dimension 3. The six planes x_i = x_j of U cut its unit
sphere in six great circles, drawn in an orthogonal view; the back halves are dashed. Checked below: the normals are
computed in an orthonormal basis of U, the sign vectors of many points of U give 6 pieces for n = 3, the sign vectors
of many points of the sphere give 24 = 4! pieces for n = 4, and any two of the six circles meet in two opposite points."""

import math
from itertools import combinations, permutations

import numpy as np

from mhb.figlib import figure


def basis(n):
    """An orthonormal basis of the vectors of R^n with coordinate sum 0."""
    out = []
    for k in range(1, n):
        v = np.array([1.0] * k + [-float(k)] + [0.0] * (n - k - 1))
        out.append(v / np.linalg.norm(v))
    return np.array(out)


def normals(n):
    F = basis(n)
    return {(i, j): F @ (np.eye(n)[i] - np.eye(n)[j]) for i, j in combinations(range(n), 2)}


def count_pieces(n, samples):
    N = normals(n)
    signs = {tuple(bool(np.dot(N[e], s) > 0) for e in sorted(N)) for s in samples}
    return len(signs)


rng = np.random.default_rng(12)
S3 = rng.normal(size=(20000, 2))
S4 = rng.normal(size=(60000, 3))
assert count_pieces(3, S3) == 6 == math.factorial(3)
assert count_pieces(4, S4) == 24 == math.factorial(4)
# the pieces are the orders: the sign vector of a point of U is the order of its coordinates
for perm in permutations(range(3)):
    x = np.array([float(perm.index(i)) for i in range(3)])
    x -= x.mean()
    assert len({x[i] for i in range(3)}) == 3

N3 = normals(3)
N4 = normals(4)
for a, b in combinations(sorted(N4), 2):
    d = np.cross(N4[a], N4[b])
    assert np.linalg.norm(d) > 1e-9          # two different planes meet in a line, so two circles in 2 points

# the view of the sphere: a turn about the vertical axis, then a tilt toward the reader
th, ph = math.radians(28), math.radians(22)
RZ = np.array([[math.cos(th), -math.sin(th), 0], [math.sin(th), math.cos(th), 0], [0, 0, 1]])
RX = np.array([[1, 0, 0], [0, math.cos(ph), -math.sin(ph)], [0, math.sin(ph), math.cos(ph)]])
VIEW = RX @ RZ        # rows 0 and 2 give the picture, row 1 the depth toward the reader


def circle_runs(m, k=240):
    """The great circle orthogonal to m, as runs of picture points, each with True for the front half."""
    m = m / np.linalg.norm(m)
    a = np.cross(m, [0.3, 0.5, 0.8])
    a /= np.linalg.norm(a)
    b = np.cross(m, a)
    runs, cur, front = [], [], None
    for i in range(k + 1):
        t = 2 * math.pi * i / k
        q = VIEW @ (math.cos(t) * a + math.sin(t) * b)
        f = q[1] < 0
        if front is None or f == front:
            cur.append((q[0], q[2]))
        else:
            cur.append((q[0], q[2]))
            runs.append((cur, front))
            cur = [(q[0], q[2])]
        front = f
    runs.append((cur, front))
    return runs


NAMES3 = {(0, 1): "x_1 = x_2", (0, 2): "x_1 = x_3", (1, 2): "x_2 = x_3"}
R = 1.0
OX = 3.1

ALT = ("Left: three lines through one point of the plane, at angles of 60 degrees, named x_1 = x_2, x_1 = x_3 and "
       "x_2 = x_3; they cut the plane into six pieces. Right: a sphere drawn as a circle, with six great circles on "
       "it; the halves of the great circles on the back of the sphere are dashed.")


@figure("d13-har-braid", size=(4.6, 2.2), aspect="equal", alt=ALT)
def braid(c):
    for e, nrm in N3.items():
        d = np.array([-nrm[1], nrm[0]]) / np.linalg.norm(nrm)
        if d[1] < 0 or (abs(d[1]) < 1e-9 and d[0] < 0):
            d = -d
        p, q = tuple(-R * d), tuple(R * d)
        c.segment(p, q, color="accent", width=1.1)
        ang = math.degrees(math.atan2(d[1], d[0]))
        c.label(q, NAMES3[e], pos=ang, size="footnotesize", gap=2.0)
    c.circle((OX, 0.0), R, color="muted", width=0.5)
    for e, nrm in N4.items():
        for pts, front in circle_runs(nrm):
            pts = [(OX + x, y) for x, y in pts]
            c.polyline(pts, color="accent", width=0.9 if front else 0.6, dash="solid" if front else "dashed")
