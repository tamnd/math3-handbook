"""T4, Chapter 8, fig:ctor-torsion.

The nine points (a w1 + b w2)/3, 0 <= a, b <= 2, in the period rectangle of y^2 + y = x^3 - x, with w1 = 2.9935 and
w2 = 2.4514i. They are (1/3)Lambda/Lambda, the image of E[3]. The three points with b = 0 (filled) give real points:
O and two points on the branch, with X > e1. The six others (open) give points with complex coordinates.

The method: the program computes wp and wp' at the eight nonzero points by the Laurent series and doubling of
alg:ctor-wp-map, checks that wp(2z) = wp(z) (so 2z = -z and 3z is a period), and checks which points are real.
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
GRID = [(a, b, (a * W1 + b * W2) / 3) for a in range(3) for b in range(3)]
for a_, b_, z in GRID:
    if (a_, b_) == (0, 0):
        continue
    X, Y = wp(complex(z), G2, G3, W1, W2)
    # 3z in Lambda means 2z = -z modulo Lambda, so wp(2z) = wp(z)
    X2, _ = wp(complex(2 * z), G2, G3, W1, W2)
    assert abs(X2 - X) < 1e-7
    real = b_ == 0
    # the point is real exactly when X and Y are real
    assert (abs(X.imag) < 1e-8 and abs(Y.imag) < 1e-8) == real
    if real:
        assert X.real > E1          # on the branch
assert sum(1 for a_, b_, z in GRID if b_ == 0) == 3

ALT = ("A rectangle with corners 0, omega_1, omega_1 + omega_2 and omega_2, and a three by three grid of points in it "
       "at (a omega_1 + b omega_2)/3. The three points on the bottom edge, 0, omega_1/3 and 2 omega_1/3, are filled; "
       "the other six are open circles.")


@figure("t4-ctor-torsion", size=(FULL * 0.75, 2.4), alt=ALT)
def torsion(c):
    w1, h = W1, W2.imag
    c.view(-0.5, w1 + 0.5, -0.5, h + 0.4)
    c.polygon([(0, 0), (w1, 0), (w1, h), (0, h)], color="muted", width=0.5)
    for k in (1, 2):
        c.helper((k * w1 / 3, 0), (k * w1 / 3, h))
        c.helper((0, k * h / 3), (w1, k * h / 3))
    for a_, b_, z in GRID:
        c.point((z.real, z.imag), r=2.2, color="accent", hollow=b_ != 0)
    c.label((0, 0), "0", pos="below left")
    c.label((w1 / 3, 0), r"\omega_1/3", pos="below")
    c.label((2 * w1 / 3, 0), r"2\omega_1/3", pos="below")
    c.label((w1, 0), r"\omega_1", pos="below right")
    c.label((0, h), r"\omega_2", pos="above left")
    c.label((0, h / 3), r"\omega_2/3", pos="left")
