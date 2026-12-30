"""G26, Chapter 11, fig:mnkp-shadow. A Reuleaux triangle and a disc of the same width w.

The Reuleaux triangle of width w = 1 is the meet of the three discs of radius w about the corners of an equilateral
triangle with the side w; its boundary is three arcs of radius w. The disc has the diameter w. Under each body the
figure draws its shadow on a horizontal line, a segment of length w, with the two vertical lines that touch the
body. The program checks on many directions that the shadows of the two bodies have the same length w, and that the
Reuleaux triangle has no centre of symmetry: its centroid c and its point reflection 2c - K do not agree.
"""

import math

import numpy as np

from mhb.figlib import figure

W = 1.0
# corners of the equilateral triangle, with the centroid at the origin
R = W / math.sqrt(3)
CORN = [np.array((R * math.cos(math.radians(90 + 120 * k)), R * math.sin(math.radians(90 + 120 * k))))
        for k in range(3)]
assert all(abs(np.linalg.norm(CORN[k] - CORN[(k + 1) % 3]) - W) < 1e-12 for k in range(3))


def reuleaux(n=60):
    """The boundary, counterclockwise: the arc about corner k joins the two other corners."""
    pts = []
    for k in range(3):
        c = CORN[k]
        p, q = CORN[(k + 1) % 3], CORN[(k + 2) % 3]
        a0 = math.atan2(p[1] - c[1], p[0] - c[0])
        a1 = math.atan2(q[1] - c[1], q[0] - c[0])
        if a1 < a0:
            a1 += 2 * math.pi
        assert abs(a1 - a0 - math.pi / 3) < 1e-12
        for j in range(n):
            t = a0 + (a1 - a0) * j / n
            pts.append(c + W * np.array((math.cos(t), math.sin(t))))
    return pts


REU = reuleaux()
DISC = [np.array((W / 2 * math.cos(t), W / 2 * math.sin(t))) for t in np.linspace(0, 2 * math.pi, 180, endpoint=False)]


def reu_support(u):
    """h(u) of the meet of three discs: the maximum over the arcs, each arc a part of a circle of radius W."""
    best = -1e9
    for k in range(3):
        c = CORN[k]
        p, q = CORN[(k + 1) % 3], CORN[(k + 2) % 3]
        # the point of the circle about c in the direction u, if it lies on the arc between p and q
        x = c + W * u
        if np.dot(x - c, p - c) >= W * W / 2 - 1e-12 and np.dot(x - c, q - c) >= W * W / 2 - 1e-12:
            best = max(best, float(np.dot(x, u)))
        best = max(best, float(np.dot(p, u)), float(np.dot(q, u)))
    return best


for t in np.linspace(0, 2 * math.pi, 721):
    u = np.array((math.cos(t), math.sin(t)))
    assert abs(reu_support(u) + reu_support(-u) - W) < 1e-12
    pr = [float(np.dot(x, u)) for x in REU]
    assert max(pr) - min(pr) <= W + 1e-12 and max(pr) - min(pr) > W - 2e-3
# no centre of symmetry: the reflection in the centroid is not the same body
up = np.array((0.0, 1.0))
assert abs(reu_support(up) - reu_support(-up)) > 0.1

ALT = ("Two shapes side by side. Left: a Reuleaux triangle, a rounded triangle bounded by three circular arcs, with "
       "one corner up. Right: a circle. Under each shape a horizontal segment, the shadow of the shape on a line, "
       "with two thin dashed vertical lines that touch the shape at its leftmost and rightmost points. Both shadows have "
       "the length w, the same for the two shapes.")

GAP = 1.0
LINE = -0.95


@figure("g26-mnkp-shadow", size=(4.4, 1.9), alt=ALT)
def shadowfig(a):
    a.view(-0.8, 2.6, -1.25, 0.8)
    a.region([tuple(p) for p in REU], color="accent", k=0.8, edge="accent")
    centre = np.array((GAP + W, 0.0))
    a.region([tuple(centre + p) for p in DISC], color="accent", k=0.8, edge="accent")
    for off, pts in ((np.zeros(2), REU), (centre, DISC)):
        xs = [off[0] + p[0] for p in pts]
        x0, x1 = min(xs), max(xs)
        i0, i1 = int(np.argmin(xs)), int(np.argmax(xs))
        a.segment((x0, pts[i0][1] + off[1]), (x0, LINE), color="muted", width=0.4, dash="dashed")
        a.segment((x1, pts[i1][1] + off[1]), (x1, LINE), color="muted", width=0.4, dash="dashed")
        a.segment((x0, LINE), (x1, LINE), color="ink", width=1.2)
        a.label(((x0 + x1) / 2, LINE), "w", pos="below", size="footnotesize")
    a.segment((-0.7, LINE), (2.5, LINE), color="muted", width=0.4)
