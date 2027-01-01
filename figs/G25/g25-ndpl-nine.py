"""G25, Chapter 6, fig:ndpl-nine. A scheme of the open figure of Desargues in the plane of order 9.

The triangles A_0 A_1 A_2 and B_0 B_1 B_2 are in perspective from C. The sides meet in X, Y and Z. In the real plane
X, Y and Z would lie on one line; in the plane of order 9 the line XZ meets the line B_1 B_2 in the point (2 + i, 2i)
and not in Y. The drawing shows this with the line XZ as a curve through X and Z that passes the point W on B_1 B_2.
The program computes X, Y and Z in the real plane and checks that W is not Y.
"""

from mhb.figlib import FULL, figure


def line(p, q):
    return (p[1] - q[1], q[0] - p[0], p[0] * q[1] - q[0] * p[1])


def meet(s, t):
    d = s[0] * t[1] - s[1] * t[0]
    return ((s[1] * t[2] - s[2] * t[1]) / d, (s[2] * t[0] - s[0] * t[2]) / d)


def at(p, d, k):
    return (p[0] + k * d[0], p[1] + k * d[1])


C = (0.0, 0.0)
D = [(1.0, 0.5), (1.0, 0.25), (1.0, -0.7)]
A = [at(C, D[0], 1.0), at(C, D[1], 1.8), at(C, D[2], 1.8)]
B = [at(C, D[0], 2.4), at(C, D[1], 3.6), at(C, D[2], 2.4)]
X = meet(line(A[0], A[1]), line(B[0], B[1]))
Y = meet(line(A[1], A[2]), line(B[1], B[2]))
Z = meet(line(A[0], A[2]), line(B[0], B[2]))
# In the real plane X, Y, Z lie on one line.
assert abs(line(X, Z)[0] * Y[0] + line(X, Z)[1] * Y[1] + line(X, Z)[2]) < 1e-9
# W: a point of the segment B_1 B_2 where the curve XZ crosses the line B_1 B_2; it is not Y.
W = (B[1][0] + 0.6 * (B[2][0] - B[1][0]), B[1][1] + 0.6 * (B[2][1] - B[1][1]))
assert abs(W[0] - Y[0]) + abs(W[1] - Y[1]) > 0.5


def bez(p, c, q, n=60):
    return [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * c[0] + t * t * q[0],
             (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * c[1] + t * t * q[1]) for t in (k / n for k in range(n + 1))]


ALT = ("Three lines from a point C on the left carry the vertices A_0, A_1, A_2 and, further out, B_0, B_1, B_2. The sides "
       "A_0 A_1 and B_0 B_1 meet in X, the sides A_1 A_2 and B_1 B_2 in Y, and the sides A_0 A_2 and B_0 B_2 in Z. A "
       "dashed curve, the line XZ of the plane of order 9, passes through X and Z and crosses the line B_1 B_2 in a "
       "point other than Y.")


@figure("g25-ndpl-nine", size=(FULL * 0.9, 3.2), alt=ALT)
def plot(a):
    for k in range(3):
        a.segment(C, at(C, D[k], B[k][0] + 0.5), color="muted", width=0.6)
    for p, q, r in ((A[0], A[1], X), (A[1], A[2], Y), (A[0], A[2], Z)):
        a.segment(p, r, color="ink", width=0.8)
        a.segment(q, r, color="ink", width=0.8)
    for p, q, r in ((B[0], B[1], X), (B[1], B[2], Y), (B[0], B[2], Z)):
        a.segment(p, r, color="series1", width=0.8)
        a.segment(q, r, color="series1", width=0.8)
    # A quadratic Bezier curve from X to Z through W: the control point c gives the value W at t = 1/2.
    c = (2 * W[0] - 0.5 * (X[0] + Z[0]), 2 * W[1] - 0.5 * (X[1] + Z[1]))
    a.curve(bez(X, c, Z), color="series2", width=1.0, dash="dashed")
    a.point(C, "C", pos="left", r=2.0)
    for k in range(3):
        a.point(A[k], "A_%d" % k, pos=["above left", "above", "below left"][k], r=2.0)
        a.point(B[k], "B_%d" % k, pos=["above", "below right", "right"][k], r=2.0, color="series1")
    a.point(X, "X", pos="right", r=2.2, color="series2")
    a.point(Z, "Z", pos="below right", r=2.2, color="series2")
    a.point(Y, "Y", pos="below left", r=2.2)
    a.point(W, None, r=2.2, hollow=True, color="series2")
