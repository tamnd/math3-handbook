"""T4, Chapter 8, fig:ctor-opening.

Left: the period rectangle of y^2 + y = x^3 - x, with the real period w1 = 2.9935 and w2 = 2.4514i from the AGM. The
bottom edge (Im z = 0) and the middle line Im z = Im(w2)/2 are drawn thick. Right: the real points of the curve, the
branch over [e1, oo) and the oval over [e3, e2]. The marked points are z_P = w2/2 + 0.92959 and 2 z_P = 1.85919, which
go to P = (0, 0) and 2P = (1, 0).

The method: the program finds the roots of 4X^3 - 4X + 1 and the periods by the AGM, computes wp and wp' at z_P and
2 z_P by the Laurent series and doubling of alg:ctor-wp-map, and checks that the points are (0, 0) and (1, 0) after
x = X, y = (Y - 1)/2.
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
for z, (x, y) in ((ZP, (0, 0)), (2 * ZP - W2, (1, 0))):
    X, Y = wp(complex(z), G2, G3, W1, W2)
    assert abs(X - x) < 1e-8 and abs((Y - 1) / 2 - y) < 1e-8
f = lambda x: 4 * x ** 3 - 4 * x + 1  # noqa: E731


def ys(x):
    s = math.sqrt(max(f(x), 0))
    return (-1 + s) / 2, (-1 - s) / 2


def branch(x0, x1, n=200):
    xs = [x0 + (x1 - x0) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    return [(x, ys(x)[1]) for x in reversed(xs)] + [(x, ys(x)[0]) for x in xs[1:]]


def oval(x0, x1, n=200):
    xs = [x0 + (x1 - x0) * (1 - math.cos(math.pi * k / n)) / 2 for k in range(n + 1)]
    return [(x, ys(x)[0]) for x in xs] + [(x, ys(x)[1]) for x in reversed(xs)][1:]


ALT = ("Two panels. Left: a rectangle with corners 0, omega_1, omega_1 + omega_2 and omega_2; its bottom edge is "
       "thick and solid, and a thick dashed line runs across its middle. A point z_P on the middle line and a point "
       "2z_P on the bottom edge are marked. Right: the real curve y^2 + y = x^3 - x, a solid branch on the right and "
       "a dashed oval on the left, with P = (0, 0) on the oval and 2P = (1, 0) on the branch.")


@figure("t4-ctor-opening", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.05), alt=ALT)
def opening(a, b):
    w1, h = W1, W2.imag
    a.view(-0.5, w1 + 0.5, -0.5, h + 0.4)
    a.polygon([(0, 0), (w1, 0), (w1, h), (0, h)], color="muted", width=0.5)
    a.segment((0, 0), (w1, 0), color="series1", width=1.6)
    a.segment((0, h / 2), (w1, h / 2), color="series2", width=1.6, dash="dashed")
    a.point((0, 0), "0", pos="below left")
    a.label((w1, 0), r"\omega_1", pos="below right")
    a.label((0, h), r"\omega_2", pos="above left")
    a.point((ZP.real, h / 2), r"z_P", pos="above")
    a.point(((2 * ZP - W2).real, 0), r"2z_P", pos="above")
    a.caption = r"$\mathbb{C}/\Lambda$"
    b.view(-1.6, 2.3, -2.4, 1.6)
    b.axes(-1.5, 2.0, -2.3, 1.3, xlabel="x", ylabel="y", xticks=(), yticks=(), over=0.15, zero="")
    b.curve(branch(E1, 1.62), color="series1")
    b.curve(oval(E3, E2), color="series2", dash="dashed")
    b.point((0, 0), "P", pos=225)
    b.point((1, 0), "2P", pos="below right")
    b.caption = r"$E(\mathbb{R})$"
