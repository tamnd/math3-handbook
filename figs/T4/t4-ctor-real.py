"""T4, Chapter 8, fig:ctor-real.

Top: the rectangular lattice of y^2 + y = x^3 - x (Delta = 37), with w1 = 2.9935 and w2 = 2.4514i from the AGM. The
lines Im z = 0 and Im z = Im(w2)/2 are drawn across; on the right, the branch and the oval they give. Bottom: the
rhombic lattice of y^2 = x^3 - 2 (Delta = -1728), with w1 = 2.1637 from the AGM of sec:ctor-periods and
w2 = w1 (1 + i sqrt 3)/2. Only the real axis is drawn; on the right, the one real piece over x >= 2^(1/3).

The method: the program computes the periods by the AGM, checks that wp is real on the drawn lines, that
wp(w1/2) = e1 for the first curve and wp(w1/2) = 2^(1/3) for the second, and that wp is not real at a point of
Im z = Im(w2)/2 for the second curve.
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
for t in (0.3, 0.9, 1.7):
    assert abs(wp(complex(t), G2, G3, W1, W2)[0].imag) < 1e-9
    assert abs(wp(t + W2 / 2, G2, G3, W1, W2)[0].imag) < 1e-9
assert abs(wp(complex(W1 / 2), G2, G3, W1, W2)[0] - E1) < 1e-9

H2, H3 = 0, 8
R1 = 2 ** (1 / 3)
BETA = math.sqrt(3 * R1 * R1 - H2 / 4)
V1 = 2 * math.pi / agm(2 * math.sqrt(BETA), math.sqrt(2 * BETA + 3 * R1))
V2 = V1 * complex(0.5, math.sqrt(3) / 2)
assert abs(V1 - 2.163681749) < 1e-8
assert abs(wp(complex(V1 / 2), H2, H3, V1, V2)[0] - R1) < 1e-9
for t in (0.3, 0.9, 1.7):
    assert abs(wp(complex(t), H2, H3, V1, V2)[0].imag) < 1e-9
assert abs(wp(0.4 + V2 / 2, H2, H3, V1, V2)[0].imag) > 0.1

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


def piece(x1, n=200):
    xs = [R1 + (x1 - R1) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    up = [(x, math.sqrt(max(x ** 3 - 2, 0))) for x in xs]
    return [(x, -y) for x, y in reversed(up)] + up[1:]


def lattice(c, w1, w2, x0, x1, y0, y1):
    for m in range(-4, 5):
        for n in range(-4, 5):
            z = m * w1 + n * w2
            if x0 - 1e-9 <= z.real <= x1 + 1e-9 and y0 - 1e-9 <= z.imag <= y1 + 1e-9:
                c.point((z.real, z.imag), r=1.6)


ALT = ("Four panels in two rows. Top left: a rectangular grid of lattice points with the cell 0, omega_1, "
       "omega_1 + omega_2, omega_2 outlined; a thick solid line along the real axis and a thick dashed line "
       "halfway up. Top right: the curve y^2 + y = x^3 - x, a solid branch and a dashed oval. Bottom left: a "
       "rhombic grid of lattice points with the cell outlined and a thick solid line along the real axis only. "
       "Bottom right: the curve y^2 = x^3 - 2, one solid piece to the right of x = 2^(1/3).")


@figure("t4-ctor-real", size=(FULL, 3.4), panels=4, cols=2, share=False, ratios=(1.15, 1), alt=ALT)
def real(a, b, c, d):
    w1, h = W1, W2.imag
    x0, x1, y0, y1 = -0.4, w1 + 0.4, -0.4, h + 0.4
    a.view(x0 - 0.1, x1 + 0.1, y0 - 0.1, y1 + 0.1)
    a.polygon([(0, 0), (w1, 0), (w1, h), (0, h)], color="muted", width=0.5)
    a.segment((x0, 0), (x1, 0), color="series1", width=1.6)
    a.segment((x0, h / 2), (x1, h / 2), color="series2", width=1.6, dash="dashed")
    lattice(a, W1, W2, x0, x1, y0, y1)
    a.label((0, 0), "0", pos="below left")
    a.label((w1, 0), r"\omega_1", pos="below right")
    a.label((0, h), r"\omega_2", pos="above left")
    a.caption = r"$\Delta = 37$"
    b.view(-1.6, 2.3, -2.4, 1.6)
    b.axes(-1.5, 2.0, -2.3, 1.3, xlabel="x", ylabel="y", xticks=(), yticks=(), over=0.15, zero="")
    b.curve(branch(E1, 1.62), color="series1")
    b.curve(oval(E3, E2), color="series2", dash="dashed")
    b.caption = r"$y^2 + y = x^3 - x$"
    v1, v2 = V1, V2
    x0, x1, y0, y1 = -0.4, v1 + v2.real + 0.4, -0.4, v2.imag + 0.4
    c.view(x0 - 0.1, x1 + 0.1, y0 - 0.1, y1 + 0.1)
    c.polygon([(0, 0), (v1, 0), (v1 + v2.real, v2.imag), (v2.real, v2.imag)], color="muted", width=0.5)
    c.segment((x0, 0), (x1, 0), color="series1", width=1.6)
    lattice(c, V1, V2, x0, x1, y0, y1)
    c.label((0, 0), "0", pos="below left")
    c.label((v1, 0), r"\omega_1", pos="below right")
    c.label((v2.real, v2.imag), r"\omega_2", pos="above left")
    c.caption = r"$\Delta = -1728$"
    d.view(-1.0, 3.0, -4.3, 4.3)
    d.axes(-0.8, 2.8, -4.2, 4.2, xlabel="x", ylabel="y", xticks=(), yticks=(), over=0.15, zero="")
    d.curve(piece(2.6), color="series1")
    d.caption = r"$y^2 = x^3 - 2$"
