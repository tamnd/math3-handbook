"""T4, Chapter 8, fig:ctor-addition.

Addition on y^2 + y = x^3 - x in its lattice form Y^2 = 4X^3 - 4X + 1 (Y = 2y + 1). Left: the period rectangle with
z_P = w2/2 + 0.92959 (the point P = (0, 1)), z_Q = 2 z_P - w2 = 1.85919 (Q = (1, 1)) and their sum z_P + z_Q =
w2/2 + 2.78878, with the vectors that add. Right: the real points, the chord Y = 1 through P and Q, its third point
P * Q = (-1, 1), and P + Q = (-1, -1), the reflection of P * Q in the X-axis. In the coordinates of the curve,
P = (0, 0), Q = 2P = (1, 0) and P + Q = 3P = (-1, -1).

The method: the program computes the periods by the AGM and wp, wp' at z_P, z_Q, z_P + z_Q and -(z_P + z_Q) by the
Laurent series and doubling of alg:ctor-wp-map, and checks the four points of the right panel.
"""

import math

from mhb.figlib import FULL, figure


def agm(a, b):
    while abs(a - b) > 1e-15 * a:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


def real_roots(g2, g3):
    p, q = -g2 / 4, -g3 / 4
    r = 2 * math.sqrt(-p / 3)
    th = math.acos(3 * q / (2 * p) * math.sqrt(-3 / p)) / 3
    out = []
    for e in sorted((r * math.cos(th - 2 * math.pi * k / 3) for k in range(3)), reverse=True):
        for _ in range(3):
            e -= (4 * e ** 3 - g2 * e - g3) / (12 * e * e - g2)
        out.append(e)
    return out


def wp(z, g2, g3, w1, w2):
    t = z.imag / w2.imag
    s = (z.real - t * w2.real) / w1
    s, t = s - round(s), t - round(t)
    z = s * w1 + t * w2
    k = 0
    while abs(z) > 0.25:
        z, k = z / 2, k + 1
    c = [0, 0, g2 / 20, g3 / 28]
    for n in range(4, 16):
        c.append(3 * sum(c[m] * c[n - m] for m in range(2, n - 1)) / ((2 * n + 1) * (n - 3)))
    X = z ** -2 + sum(c[n] * z ** (2 * n - 2) for n in range(2, 16))
    Y = -2 * z ** -3 + sum(c[n] * (2 * n - 2) * z ** (2 * n - 3) for n in range(2, 16))
    for _ in range(k):
        m = (12 * X * X - g2) / (2 * Y)
        X2 = m * m / 4 - 2 * X
        X, Y = X2, -Y - m * (X2 - X)
    return X, Y


G2, G3 = 4, -1
E1, E2, E3 = real_roots(G2, G3)
W1 = math.pi / agm(math.sqrt(E1 - E3), math.sqrt(E1 - E2))
W2 = 1j * math.pi / agm(math.sqrt(E1 - E3), math.sqrt(E2 - E3))
assert abs(W1 - 2.9934586462) < 1e-9 and abs(W2.imag - 2.4513893820) < 1e-9
ZP = W2 / 2 + 0.9295927152853957
ZQ = 2 * ZP - W2
ZS = ZP + ZQ
assert ZS.real < W1
# in the lattice form Y = 2y + 1: P = (0, 1), Q = (1, 1), P * Q = (-1, 1), P + Q = (-1, -1)
for z, pt in ((ZP, (0, 1)), (ZQ, (1, 1)), (ZS, (-1, -1)), (-ZS, (-1, 1))):
    X, Y = wp(complex(z), G2, G3, W1, W2)
    assert abs(X - pt[0]) < 1e-8 and abs(Y - pt[1]) < 1e-8
f = lambda x: 4 * x ** 3 - 4 * x + 1  # noqa: E731
assert f(0) == f(1) == f(-1) == 1


def branch(x0, x1, n=200):
    xs = [x0 + (x1 - x0) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(f(x), 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


def oval(x0, x1, n=200):
    xs = [x0 + (x1 - x0) * (1 - math.cos(math.pi * k / n)) / 2 for k in range(n + 1)]
    top = [(x, math.sqrt(max(f(x), 0))) for x in xs]
    return top + [(x, -y) for x, y in reversed(top)][1:]


ALT = ("Two panels. Left: a rectangle with corner 0; an arrow from 0 to a point z_P in the middle, then an arrow from "
       "z_P to z_P + z_Q near the right side, and the point z_Q on the bottom edge. Right: the real curve "
       "Y^2 = 4X^3 - 4X + 1, an oval and a branch; the horizontal line Y = 1 through P on the oval, Q on the branch and "
       "P * Q on the oval, and a vertical dashed segment from P * Q down to P + Q.")


@figure("t4-ctor-addition", size=(FULL, 2.5), panels=2, share=False, ratios=(1, 1.05), alt=ALT)
def addition(a, b):
    w1, h = W1, W2.imag
    a.view(-0.5, w1 + 0.5, -0.5, h + 0.4)
    a.polygon([(0, 0), (w1, 0), (w1, h), (0, h)], color="muted", width=0.5)
    a.point((0, 0), "0", pos="below left")
    a.label((w1, 0), r"\omega_1", pos="below right")
    a.label((0, h), r"\omega_2", pos="above left")
    p, q, s = (ZP.real, ZP.imag), (ZQ.real, 0.0), (ZS.real, ZS.imag)
    a.arrow((0, 0), p, color="accent", width=1.0)
    a.arrow(p, s, color="accent", width=1.0)
    a.arrow((0, 0), q, color="muted", width=0.6, dash="dashed")
    a.point(p, r"z_P", pos="above")
    a.point(q, r"z_Q", pos="above")
    a.point(s, r"z_P + z_Q", pos="above left")
    a.caption = "add the numbers"
    b.view(-2.3, 2.0, -2.2, 2.2)
    b.axes(-1.5, 1.7, -2.1, 2.0, xlabel="X", ylabel="Y", xticks=(), yticks=(), over=0.15, zero="")
    b.curve(branch(E1, 1.38))
    b.curve(oval(E3, E2))
    b.segment((-1.15, 1), (1.6, 1), color="ink", width=0.8)
    b.helper((-1, 1), (-1, -1))
    b.point((0, 1), "P", pos="above right")
    b.point((1, 1), "Q", pos="above left")
    b.point((-1, 1), r"P * Q", pos="above left")
    b.point((-1, -1), r"P + Q", pos="below left")
    b.caption = "the chord rule"
