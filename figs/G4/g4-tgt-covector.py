"""G4, Chapter 2, fig:tgt-covector.

Two panels over the window [0.6, 1.4] x [0.2, 0.8] about the point p = (1, 0.5). (a) The level curves f = 0.25 k of
f(x, y) = x^2 + 2 y^2, the ellipses (x, y) = (sqrt(c) cos s, sqrt(c / 2) sin s) for c = 0.25 k, clipped to the window.
(b) The level lines 2x + 2y = 0.25 k of the covector df_p = 2 dx + 2 dy, clipped to the window. In both panels the
vector v = (0.25, 0.125) is drawn at p.

The program checks that df_p = (2, 2) by central differences, that p lies on the line and the curve with k = 6 and
12 for (a) and (b), and that v goes from the line k = 12 to the line k = 15, so that df_p(v) = 0.75 = 3 x 0.25.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

X0, X1, Y0, Y1 = 0.6, 1.4, 0.2, 0.8
P = np.array([1.0, 0.5])
V = np.array([0.25, 0.125])


def f(x, y):
    return x * x + 2 * y * y


H = 1e-6
DF = np.array([(f(1 + H, 0.5) - f(1 - H, 0.5)) / (2 * H), (f(1, 0.5 + H) - f(1, 0.5 - H)) / (2 * H)])
assert np.allclose(DF, (2, 2), atol=1e-8)
DF = np.array([2.0, 2.0])
assert abs(f(*P) - 0.25 * 6) < 1e-12 and abs(DF @ P - 0.25 * 12) < 1e-12
assert abs(DF @ (P + V) - 0.25 * 15) < 1e-12 and abs(DF @ V - 0.75) < 1e-12


def inside(q):
    return X0 <= q[0] <= X1 and Y0 <= q[1] <= Y1


def pieces(pts):
    """The runs of consecutive points inside the window."""
    out, run = [], []
    for q in pts:
        if inside(q):
            run.append(q)
        elif run:
            out.append(run)
            run = []
    if run:
        out.append(run)
    return [r for r in out if len(r) > 1]


ALT = ("Two panels over the same small square about a point p. On the left, curved level lines of a function, "
       "parts of nested ellipses. On the right, parallel straight level lines of the covector, equally spaced. In both "
       "panels an arrow v starts at p; on the right it ends on the third line after the line through p.")


def frame(c):
    c.view(X0, X1, Y0, Y1)
    c.path([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], color="muted", width=0.4, closed=True)


@figure("g4-tgt-covector", size=(FULL, 2.4), panels=2, share=True, alt=ALT)
def covector(a, b):
    frame(a)
    for k in range(1, 20):
        c = 0.25 * k
        pts = [np.array([math.sqrt(c) * math.cos(s), math.sqrt(c / 2) * math.sin(s)])
               for s in np.linspace(-0.2, math.pi / 2 + 0.2, 600)]
        for r in pieces(pts):
            a.path(r, color="series4" if k != 6 else "series1", width=0.6 if k != 6 else 0.9)
    frame(b)
    for k in range(6, 18):
        b.line((0.125 * k, 0), (0, 0.125 * k), color="series4" if k != 12 else "series1", width=0.6 if k != 12 else 0.9)
    for c in (a, b):
        c.arrow(P, P + V, color="series2", width=1.1)
        c.point(P)
        c.label(P, "p", pos="below left")
        c.label(P + V, r"\mathbf{v}", pos="above", color="series2")
