"""T4, Chapter 8, fig:ctor-loops.

Left: the period rectangle of y^2 + y = x^3 - x (w1 = 2.9935, w2 = 2.4514i) with the loop alpha along the real axis,
from 0 to w1, and the loop beta along the vertical line Re z = w1/2, from w1/2 to w1/2 + w2. Middle: the same loops
on the torus, with z = s w1 + t w2 sent to the point (u, v) = (2 pi s, 2 pi t) of eq:surf-torus: alpha is the
outer circle v = 0 and beta the circle u = pi round the tube; they meet once. Right: the X-axis. On alpha, X = wp(z)
runs from oo down to e1 and back; on beta it runs from e1 down to e2 and back. So the integrals of dX/Y along them
are w1 and w2.

The method: the program computes the periods by the AGM, checks that wp is real on both loops with the ranges above
(Laurent series and doubling of alg:ctor-wp-map), checks the integrals of dX/sqrt(4X^3 - g2 X - g3) over [e1, oo)
and [e2, e1] numerically against w1/2 and |w2|/2, and draws the torus as in fig:ctor-torus.
"""

import math

import numpy as np

from mhb.figlib import FULL, Camera, figure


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


CAM = Camera(145, 30)
EYE = CAM.eye
R, r = 2.0, 0.75


def torus(u, v):
    return np.array([(R + r * math.cos(v)) * math.cos(u), (R + r * math.cos(v)) * math.sin(u), r * math.sin(v)])


def inside_torus(q):
    return (math.hypot(q[0], q[1]) - R) ** 2 + q[2] ** 2 - r * r < -1e-9


def hidden(p, inside, normal):
    p = p + 2e-3 * normal
    for t in np.arange(0.01, 8.0, 0.01):
        if inside(p + t * EYE):
            return True
    return False


def runs(pts3, inside, normals):
    """Split a sampled curve in space into its visible and hidden runs, projected to the page."""
    out, cur, state = [], [], None
    for p, n in zip(pts3, normals):
        h = hidden(p, inside, n)
        if state is not None and h != state:
            out.append((state, cur))
            cur = cur[-1:]
        cur.append(tuple(CAM.project(p)))
        state = h
    out.append((state, cur))
    return [(h, c) for h, c in out if len(c) > 1]


def tnormal(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def draw_torus(c, curves):
    """The outline of the torus, and the marked curves (lists of (u, v)) with their colours and dashes."""
    for sign in (1, -1):
        pts, ns = [], []
        for u in np.linspace(0, 2 * math.pi, 361):
            A = math.cos(u) * EYE[0] + math.sin(u) * EYE[1]
            v = math.atan2(sign * A, -sign * EYE[2])
            pts.append(torus(u, v))
            ns.append(tnormal(u, v))
        for h, run in runs(pts, inside_torus, ns):
            if not h:
                c.path(run, color="ink", width=0.8)
    for uv, color, dash in curves:
        pts = [torus(u, v) for u, v in uv]
        ns = [tnormal(u, v) for u, v in uv]
        for h, run in runs(pts, inside_torus, ns):
            if h:
                c.path(run, color="muted", width=0.5, dash="dashed")
            else:
                c.path(run, color=color, width=1.4, dash=dash)


G2, G3 = 4, -1
E1, E2, E3 = real_roots(G2, G3)
W1 = math.pi / agm(math.sqrt(E1 - E3), math.sqrt(E1 - E2))
W2 = 1j * math.pi / agm(math.sqrt(E1 - E3), math.sqrt(E2 - E3))
assert abs(W1 - 2.9934586462) < 1e-9 and abs(W2.imag - 2.4513893820) < 1e-9
# wp is real on both loops, in [e1, oo) on alpha and in [e2, e1] on beta
for k in range(1, 20):
    X, _ = wp(complex(k * W1 / 20), G2, G3, W1, W2)
    assert abs(X.imag) < 1e-7 and X.real >= E1 - 1e-9
    X, _ = wp(complex(W1 / 2 + k * W2 / 20), G2, G3, W1, W2)
    assert abs(X.imag) < 1e-7 and E2 - 1e-9 <= X.real <= E1 + 1e-9
F = lambda x: 4 * x ** 3 - G2 * x - G3  # noqa: E731
# int_{e1}^oo dX/sqrt(F) = w1/2 with X = e1 + s^2, and int_{e2}^{e1} dX/sqrt(-F) = |w2|/2 with X = e2 + (e1 - e2) sin^2
N = 20000
I1 = sum(2 / math.sqrt((s * s + E1 - E2) * (s * s + E1 - E3) * 4) * 0.004
         for s in ((k + 0.5) * 0.004 for k in range(N * 40)))
I2 = sum(2 * (E1 - E2) * math.sin(t) * math.cos(t) / math.sqrt(-F(E2 + (E1 - E2) * math.sin(t) ** 2))
         * (math.pi / 2 / N) for t in ((k + 0.5) * math.pi / 2 / N for k in range(N)))
assert abs(I1 - W1 / 2) < 2e-3 and abs(I2 - W2.imag / 2) < 1e-6
U0 = math.pi
S = np.linspace(0, 2 * math.pi, 241)
ALPHA = [(u, 0.0) for u in S]
BETA = [(U0, v) for v in S]

ALT = ("Three panels. Left: a rectangle with a solid arrow alpha along its bottom edge and a dashed arrow beta up its "
       "middle. Middle: a torus with a solid circle alpha round its outside and a dashed circle beta round its tube, "
       "meeting once. Right: a horizontal X-axis with the points e_3, e_2 and e_1; a solid double arrow alpha over "
       "the ray from e_1 to the right, and a dashed double arrow beta over the segment from e_2 to e_1.")


@figure("t4-ctor-loops", size=(FULL, 1.9), panels=3, share=False, ratios=(1, 1.25, 1.1), alt=ALT)
def loops(a, b, c):
    w1, h = W1, W2.imag
    a.view(-0.4, w1 + 0.5, -0.4, h + 0.35)
    a.polygon([(0, 0), (w1, 0), (w1, h), (0, h)], color="muted", width=0.5)
    a.arrow((0, 0), (w1, 0), color="series1", width=1.4)
    a.arrow((w1 / 2, 0), (w1 / 2, h), color="series2", width=1.4, dash="dashed")
    a.label((w1 * 0.3, 0), r"\alpha", pos="above", gap=3)
    a.label((w1 / 2, h * 0.72), r"\beta", pos="right", gap=3)
    a.label((0, 0), "0", pos="below left")
    a.label((w1, 0), r"\omega_1", pos="below")
    a.label((0, h), r"\omega_2", pos="left")
    a.caption = r"$\mathbb{C}/\Lambda$"
    draw_torus(b, [(ALPHA, "series1", "solid"), (BETA, "series2", "dashed")])
    pa = min((CAM.project(torus(2 * math.pi * k / 360, 0.0)) for k in range(360)), key=lambda p: p[0])
    pb = min((CAM.project(torus(U0, 2 * math.pi * k / 360)) for k in range(360)), key=lambda p: p[1])
    b.label(tuple(pa), r"\alpha", pos="left", gap=3)
    b.label(tuple(pb), r"\beta", pos="below", gap=3)
    b.caption = "the torus"
    c.view(-1.5, 2.3, -0.7, 1.0)
    c.path([(-1.4, 0), (2.15, 0)], color="ink", width=0.5, arrow="->")
    c.label((2.15, 0), "X", pos="below left", gap=2)
    for e, name in ((E3, "e_3"), (E2, "e_2"), (E1, "e_1")):
        c.tick((e, 0), (0, 1))
        c.label((e, 0), name, pos="below", gap=3)
    c.path([(E1, 0.35), (2.0, 0.35)], color="series1", width=1.4, arrow="<->")
    c.path([(E2, 0.35), (E1, 0.35)], color="series2", width=1.4, dash="dashed", arrow="<->")
    c.label((1.45, 0.35), r"\alpha", pos="above", gap=3)
    c.label(((E1 + E2) / 2, 0.35), r"\beta", pos="above", gap=3)
    c.caption = r"$X = \wp(z)$"
