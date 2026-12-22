"""N11, Chapter 6, fig:esc-cover. A smooth domain, covered by images of half-balls and by balls inside.

The boundary is r = 1.3 + 0.05 cos 3t. A half-ball goes to the domain by y -> (y1, y2 + psi(y1)) in the frame of the
tangent and the inner normal. The program checks on a grid that the sets of half size cover the domain and that
the balls of full size lie in it.
"""

import math

from mhb.figlib import FULL, figure

RHO, PATCHES, RING = 1.0, 14, 11


def edge(t):
    r = 1.3 + 0.05 * math.cos(3 * t)
    return r * math.cos(t), r * math.sin(t)


BOUNDARY = [edge(2 * math.pi * i / 720) for i in range(720)]


def frame(t):
    p, q, d = edge(t), edge(t + 1e-5), edge(t - 1e-5)
    n = math.hypot(q[0] - d[0], q[1] - d[1])
    tx, ty = (q[0] - d[0]) / n, (q[1] - d[1]) / n
    return p, (tx, ty), (-ty, tx)


def height(t, y1):
    """psi(y1): the height of the boundary over the tangent at the point t, by bisection."""
    p, a, b = frame(t)
    lo, hi = t - 1.45, t + 1.45
    for _ in range(50):
        m = (lo + hi) / 2
        q = edge(m)
        lo, hi = (m, hi) if (q[0] - p[0]) * a[0] + (q[1] - p[1]) * a[1] < y1 else (lo, m)
    q = edge(lo)
    return (q[0] - p[0]) * b[0] + (q[1] - p[1]) * b[1]


def patch(t, s):
    """The image of the half-circle of radius s and of its flat side."""
    p, a, b = frame(t)
    ys = [(s * math.cos(math.pi * i / 40), s * math.sin(math.pi * i / 40)) for i in range(41)]
    ys += [(-s + 2 * s * i / 40, 0) for i in range(1, 40)]
    out = []
    for y in ys:
        h = y[1] + height(t, y[0])
        out.append((p[0] + y[0] * a[0] + h * b[0], p[1] + y[0] * a[1] + h * b[1]))
    return out


def inside(q, poly):
    odd = False
    for (x, y), (z, w) in zip(poly, poly[1:] + poly[:1]):
        if (y > q[1]) != (w > q[1]) and q[0] < x + (q[1] - y) * (z - x) / (w - y):
            odd = not odd
    return odd


def room(c):
    return min(math.hypot(c[0] - x, c[1] - y) for x, y in BOUNDARY)


TS = [2 * math.pi * (i + 0.5) / PATCHES for i in range(PATCHES)]
HALVES = [patch(t, RHO / 2) for t in TS]
CENTERS = [(0.0, 0.0)] + [(0.7 * math.cos(2 * math.pi * i / RING), 0.7 * math.sin(2 * math.pi * i / RING))
                          for i in range(RING)]
BALLS = [(c, 0.98 * room(c)) for c in CENTERS]
for I in range(-45, 46):
    for J in range(-45, 46):
        Q = (I * 0.03, J * 0.03)
        if inside(Q, BOUNDARY) and room(Q) > 0.02:
            assert any(math.hypot(Q[0] - c[0], Q[1] - c[1]) < r / 2 for c, r in BALLS) or any(
                inside(Q, h) for h in HALVES), Q

ALT = ("A round domain with a slightly wavy boundary. Fourteen bent half-discs stand along the boundary and overlap. "
       "One large disc in the middle and eleven smaller discs around it cover the rest. A thin dashed curve shows "
       "a half-disc and a disc of twice the size.")


@figure("n11-esc-cover", size=(FULL * 0.6, 2.8), aspect="equal", alt=ALT)
def draw(c):
    c.view(-1.4, 1.4, -1.4, 1.4)
    for h in HALVES:
        c.path(h, color="accent", width=0.8, closed=True)
    for p, r in BALLS:
        c.circle(p, r / 2, color="muted", width=0.8)
    c.path(patch(TS[3], RHO), color="accent", width=0.7, dash="dashed", closed=True)
    c.path(BOUNDARY, color="ink", width=1.4, closed=True)
    c.circle(BALLS[8][0], BALLS[8][1], color="ink", width=0.7, dash="dashed")
