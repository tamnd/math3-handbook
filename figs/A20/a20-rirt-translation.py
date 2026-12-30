"""A20, Chapter 4, fig:rirt-translation. The translation t_theta = r_0 r_theta of type A_2 on the weights of level
one, in a Euclidean plane with (theta | theta) = 2 and theta along the first axis. The reflection r_theta is the
reflection in H_{theta, 0} = {(x | theta) = 0}, and r_0 is the reflection in H_{theta, 1} = {(x | theta) = 1}, that is
y -> y - ((y | theta) - 1) theta. Checked: r_0 r_theta x = x + theta for the drawn point x and for a grid of other
points, and the two walls are parallel at the distance 1/sqrt 2, half the length of theta."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from math import sqrt  # noqa: E402

TH = (sqrt(2), 0.0)
A1 = (sqrt(2) / 2, -sqrt(6) / 2)
A2 = (sqrt(2) / 2, sqrt(6) / 2)
assert abs(A1[0] + A2[0] - TH[0]) < 1e-12 and abs(A1[1] + A2[1]) < 1e-12


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def mirror(y, b, k):
    """The reflection of y in the line (x | b) = k, for (b | b) = 2."""
    s = dot(y, b) - k
    return (y[0] - s * b[0], y[1] - s * b[1])


X = (0.30, 0.55)
RX = mirror(X, TH, 0)
TX = mirror(RX, TH, 1)
assert abs(TX[0] - X[0] - TH[0]) < 1e-12 and abs(TX[1] - X[1]) < 1e-12
for i in range(-3, 4):
    for j in range(-3, 4):
        y = (0.37 * i, 0.29 * j)
        z = mirror(mirror(y, TH, 0), TH, 1)
        assert abs(z[0] - y[0] - TH[0]) < 1e-12 and abs(z[1] - y[1]) < 1e-12
W0, W1 = 0.0, 1 / sqrt(2)                # the first coordinates of H_{theta, 0} and H_{theta, 1}
assert abs(W1 - W0 - sqrt(dot(TH, TH)) / 2) < 1e-12

Y0, Y1 = -0.4, 1.5
XL, XR = -0.9, 2.3


def arch(p, q, h, n=40):
    pts = []
    for k in range(n + 1):
        t = 0.1 + 0.8 * k / n
        pts.append((p[0] + t * (q[0] - p[0]), p[1] + 4 * h * t * (1 - t)))
    return pts


ALT = ("Two vertical lines, H_theta,0 on the left and H_theta,1 on the right. A point x lies just right of the left "
       "line. Its mirror image r_theta x lies just left of the left "
       "line at the same height, and the mirror image of r_theta x in the right line is the point x + theta, further "
       "right. Curved arrows marked r_theta and r_0 show the two reflections, and a straight arrow marked theta goes "
       "from x to x + theta below them.")


@figure("a20-rirt-translation", size=(FULL, 2.6), panels=1, aspect="equal", alt=ALT)
def draw(c):
    c.view(XL, XR, Y0, Y1)
    for w, name in ((W0, r"H_{\theta, 0}"), (W1, r"H_{\theta, 1}")):
        c.segment((w, Y0), (w, Y1 - 0.25), color="ink", width=0.9)
        c.label((w, Y1 - 0.25), name, pos="above", size="footnotesize", gap=2.0, halo=True)
    c.path(arch(X, RX, -0.3), color="accent", width=0.8, arrow="->")
    c.path(arch(RX, TX, 0.55), color="accent", width=0.8, arrow="->")
    c.label((-0.17, X[1] - 0.22), r"r_\theta", pos="below left", size="footnotesize", gap=2.0)
    m = W1 + 0.35
    t = (m - RX[0]) / (TX[0] - RX[0])
    c.label((m, X[1] + 4 * 0.55 * t * (1 - t)), "r_0", pos="above right", size="footnotesize", gap=2.0)
    d = 0.65
    c.arrow((X[0], X[1] - d), (TX[0], TX[1] - d), color="ink", width=0.7, label=r"\theta", pos="below", at=0.5)
    c.segment(X, (X[0], X[1] - d), color="muted", width=0.4, dash="dotted")
    c.segment(TX, (TX[0], TX[1] - d), color="muted", width=0.4, dash="dotted")
    c.point(X, "x", pos="below right", halo=True)
    c.point(RX, r"r_\theta x", pos="below left", halo=True)
    c.point(TX, r"x + \theta", pos="below right", halo=True)
