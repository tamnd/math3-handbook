"""F11, Chapter 7, fig:trnc-connected. A 0-connected map and a map that is not 0-connected.

Each panel has a box for A above a segment for B, and an arrow f from A down to B. Over three points of B the box
holds the fibers of f, drawn as ovals. In the left panel every fiber is one oval, so one piece. In the right panel the
fiber over the middle point b' is two ovals, one above the other. The program checks the number of pieces of each
fiber, that every oval stays in its box and over its point, that no two ovals meet, and that every label keeps clear of
every line.
"""

import numpy as np

from f11trnc import clear, ellipse, spot
from mhb.figlib import figure

W, H = 4.6, 2.0
X0 = [0.0, 2.35]
BOX = (0.45, 0.8, 2.05, 1.65)
XS = [0.85, 1.25, 1.65]
YB = 0.35


def fibers(k):
    """The fibers of panel k: for each point of B a list of ovals (center x, center y, rx, ry)."""
    x0 = X0[k]
    out = []
    for j, x in enumerate(XS):
        if k == 1 and j == 1:
            out.append([(x0 + x, 1.43, 0.1, 0.13), (x0 + x, 1.02, 0.1, 0.13)])
        else:
            out.append([(x0 + x, 1.225, 0.11, 0.32)])
    return out


PIECES = [[len(f) for f in fibers(k)] for k in range(2)]
assert PIECES == [[1, 1, 1], [1, 2, 1]]
LINES = []
for k in range(2):
    x0 = X0[k]
    box = np.array([[x0 + BOX[0], BOX[1]], [x0 + BOX[2], BOX[1]], [x0 + BOX[2], BOX[3]], [x0 + BOX[0], BOX[3]],
                    [x0 + BOX[0], BOX[1]]])
    LINES.append(box)
    LINES.append(np.array([[x0 + BOX[0], YB], [x0 + BOX[2], YB]]))
    LINES.append(np.array([[x0 + 0.25, 1.15], [x0 + 0.25, 0.5]]))
    ovals = [ellipse(*o) for f in fibers(k) for o in f]
    for e in ovals:
        assert np.all((e[:, 0] > x0 + BOX[0]) & (e[:, 0] < x0 + BOX[2]) & (e[:, 1] > BOX[1]) & (e[:, 1] < BOX[3]))
    for j, f in enumerate(fibers(k)):
        assert all(abs(o[0] - (x0 + XS[j])) < 1e-12 for o in f)
    f = fibers(k)[1]
    if len(f) == 2:
        assert f[0][1] - f[0][3] > f[1][1] + f[1][3]
    LINES.extend(ovals)
LABS = []
for k, (b, fib, col) in enumerate(((r"b", r"\mathrm{fib}_f(b)", "series1"), (r"b'", r"\mathrm{fib}_f(b')", "series2"))):
    x0 = X0[k]
    LABS += [
        (np.array([x0 + 0.25, 1.225 + 0.13]), (0.06, 0.06), r"A", "ink"),
        (np.array([x0 + 0.25, YB]), (0.06, 0.06), r"B", "ink"),
        (spot((x0 + 0.25, 0.8), "left", (0.03, 0.05), 0.04), (0.03, 0.05), r"f", "ink"),
        (spot((x0 + XS[1], YB), "below", (0.06, 0.05)), (0.06, 0.05), b, "ink"),
        (spot((x0 + XS[1], BOX[3]), "above", (0.3, 0.06), 0.06), (0.3, 0.06), fib, col),
    ]
for q, half, _, _ in LABS:
    assert clear(q, half, LINES), q
    assert half[0] < q[0] < W - half[0] and half[1] < q[1] < H - half[1]
ALT = ("Two panels. In each, a box A above a segment B, and an arrow f down from A to B. Over three points of B the "
       "box holds the fibers of f as ovals. On the left each fiber is one oval; the middle one is labeled fib f of b. "
       "On the right the fiber over the middle point b prime is two separate ovals, one above the other.")


@figure("f11-trnc-connected", size=(W, H), alt=ALT)
def connected(c):
    c.view(0, W, 0, H)
    c.segment((W / 2, 0.15), (W / 2, H - 0.15), color="light", width=0.5)
    for k in range(2):
        x0 = X0[k]
        c.rounded_rect(x0 + BOX[0], BOX[1], x0 + BOX[2], BOX[3], 0.08, color="muted", width=0.6)
        c.segment((x0 + BOX[0], YB), (x0 + BOX[2], YB), color="ink", width=0.8)
        c.arrow((x0 + 0.25, 1.15), (x0 + 0.25, 0.5), color="ink", width=0.6)
        for j, f in enumerate(fibers(k)):
            col = "series2" if len(f) == 2 else "series1"
            for o in f:
                c.path(ellipse(*o), color=col, width=0.9, closed=True)
            c.point((x0 + XS[j], YB), r=2.0)
    for q, _, t, col in LABS:
        c.label(q, t, pos="center", size="scriptsize", color=col)
