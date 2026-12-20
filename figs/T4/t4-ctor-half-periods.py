"""T4, Chapter 8, fig:ctor-half-periods.

Left: the period rectangle of y^2 + y = x^3 - x with the half periods w1/2, (w1 + w2)/2 and w2/2, each labelled with
the value of wp there: e1 = 0.837565, e2 = 0.269594 and e3 = -1.107160. Right: the graph of 4X^3 - 4X + 1 with its
three roots e3 < e2 < e1, each marked in the colour of its half period.

The method: the program finds the roots by the trigonometric formula and Newton's method, the periods by the AGM, and
checks wp = e_i and wp' = 0 at the half periods by the Laurent series and doubling of alg:ctor-wp-map.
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
assert abs(E1 - 0.837565) < 1e-6 and abs(E2 - 0.269594) < 1e-6 and abs(E3 + 1.107160) < 1e-6
HALF = [(W1 / 2, E1, "e_1"), ((W1 + W2) / 2, E2, "e_2"), (W2 / 2, E3, "e_3")]
for z, e, _ in HALF:
    X, Y = wp(complex(z), G2, G3, W1, W2)
    assert abs(X - e) < 1e-8 and abs(Y) < 1e-8
f = lambda x: 4 * x ** 3 - 4 * x + 1  # noqa: E731
COL = ["series1", "series2", "series3"]

ALT = ("Two panels. Left: a rectangle with corners 0, omega_1, omega_1 + omega_2 and omega_2, with three marked "
       "points: omega_1/2 on the bottom edge labelled e_1, the centre labelled e_2, and omega_2/2 on the left edge "
       "labelled e_3. Right: the graph of 4X^3 - 4X + 1, which crosses the X-axis three times, at e_3 near -1.1, at "
       "e_2 near 0.27 and at e_1 near 0.84.")


@figure("t4-ctor-half-periods", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.1), aspect="auto", alt=ALT)
def half_periods(a, b):
    w1, h = W1, W2.imag
    a.aspect = "equal"
    a.view(-0.7, w1 + 0.5, -0.5, h + 0.4)
    a.polygon([(0, 0), (w1, 0), (w1, h), (0, h)], color="muted", width=0.5)
    a.point((0, 0), "0", pos="below left")
    a.label((w1, 0), r"\omega_1", pos="below right")
    a.label((0, h), r"\omega_2", pos="above left")
    pos = ["above", "above", "right"]
    for (z, e, name), col, p in zip(HALF, COL, pos):
        a.point((z.real, z.imag), name, pos=p, color=col, r=2.4)
    a.label((w1 / 2, 0), r"\tfrac{\omega_1}{2}", pos="below", size="footnotesize", gap=7)
    a.label((0, h / 2), r"\tfrac{\omega_2}{2}", pos="left", size="footnotesize", gap=7)
    a.caption = "the half periods"
    b.view(-1.6, 1.5, -2.6, 3.0)
    b.axes(-1.45, 1.25, -2.4, 2.7, xlabel="X", ylabel="", xticks=(-1, 1), yticks=(), over=0.12)
    b.function(f, -1.35, 1.2, ymax=2.7, color="ink", width=1.0)
    for (z, e, name), col, p in zip(HALF, COL, ["above left", "above right", "above left"]):
        b.point((e, 0), name, pos=p, color=col, r=2.4)
    b.caption = r"$4X^3 - 4X + 1$"
