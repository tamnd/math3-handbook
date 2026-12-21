"""G5, Chapter 10, fig:cup-intersection. The cup product on the torus as the one point where two curves meet.

(a) The unit square with the sides glued, a on the bottom and the top and b on the sides, with the curve A' at
x = 0.6 and the curve B' at y = 0.4; they meet at one point. (b) The torus of revolution
((R + r cos v) cos u, (R + r cos v) sin u, r sin v) with R = 2 and r = 0.75, seen by an orthographic camera from
(0, -cos e, sin e) with e = 28 degrees. A' is the meridian u = u0 = -pi/2 + 0.45 and B' the longitude v = v0 = 0.9;
they meet in the point (u0, v0). A point of a curve is visible when its normal faces the camera and the ray from it
to the camera misses the solid torus; hidden parts are dashed. The program checks that the meridian and the
longitude meet in exactly one point, that this point is visible, and that the outline points have normals orthogonal
to the direction of the camera.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

XA, YB = 0.6, 0.4
R, RT = 2.0, 0.75
E = math.radians(28)
VC = np.array([0.0, -math.cos(E), math.sin(E)])
SX = np.array([1.0, 0.0, 0.0])
SY = np.array([0.0, math.sin(E), math.cos(E)])
U0, V0 = -math.pi / 2 + 0.45, 0.9


def point(u, v):
    return np.array([(R + RT * math.cos(v)) * math.cos(u), (R + RT * math.cos(v)) * math.sin(u), RT * math.sin(v)])


def normal(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def inside(p):
    return (math.hypot(p[0], p[1]) - R) ** 2 + p[2] ** 2 < RT * RT


def visible(u, v):
    p, n = point(u, v), normal(u, v)
    if n @ VC < -1e-9:
        return False
    q = p + 0.02 * n
    return not any(inside(q + t * VC) for t in np.linspace(0.01, 8.0, 400))


def proj(p):
    return (float(p @ SX), float(p @ SY))


def runs(pts, vis):
    n = len(pts)
    start = next((i for i in range(n) if vis[i] != vis[i - 1]), 0)
    out, cur = [], [pts[start]]
    for k in range(1, n + 1):
        i = (start + k) % n
        if vis[i] == vis[(i - 1) % n]:
            cur.append(pts[i])
        else:
            out.append((vis[(i - 1) % n], cur + [pts[i]]))
            cur = [pts[i]]
    out.append((vis[(start - 1) % n], cur))
    return out


T = np.linspace(0, 2 * math.pi, 240, endpoint=False)
MERID = [(U0, v) for v in T]
LONG = [(u, V0) for u in T]
# the meridian is u = U0 and the longitude v = V0; away from v = V0 the meridian keeps a distance from the longitude
FINE = np.linspace(0, 2 * math.pi, 1440, endpoint=False)
assert all(min(np.linalg.norm(point(U0, v) - point(u, V0)) for u in FINE) > 1e-3 for v in T if abs(v - V0) > 0.05)
assert visible(U0, V0)


def outline():
    out = []
    for shift in (0.0, math.pi):
        vs = [math.atan2(math.sin(u) * math.cos(E), math.sin(E)) + shift for u in T]
        for u, v in zip(T, vs):
            assert abs(normal(u, v) @ VC) < 1e-9
        out.append(runs([proj(point(u, v)) for u, v in zip(T, vs)], [visible(u, v) for u, v in zip(T, vs)]))
    return out


def draw_runs(c, rs, color, width, hidden="dashed"):
    for vis, pts in rs:
        if len(pts) < 2:
            continue
        if vis:
            c.path(pts, color=color, width=width)
        elif hidden:
            c.path(pts, color=color, width=width * 0.7, dash=hidden)


ALT = ("Two pictures. Left: a square whose opposite sides are glued, with a vertical coloured line A prime and a "
       "horizontal line B prime in a second colour that meet in one dot. Right: a torus seen from a little above, "
       "with a small circle A prime round the tube and a long circle B prime round the hole; they meet in one dot "
       "on the front of the torus, and their hidden parts are dashed.")


@figure("g5-cup-intersection", size=(FULL * 0.92, 2.0), panels=2, ratios=(1, 2.2), share=False, alt=ALT)
def plot(a, b):
    a.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="series1", k=0.92)
    for (p, q, x) in (((0, 0), (1, 0), "a"), ((0, 1), (1, 1), "a"), ((0, 0), (0, 1), "b"), ((1, 0), (1, 1), "b")):
        p, q = np.array(p, float), np.array(q, float)
        a.segment(p, q, width=0.8)
        a.arrow(p + 0.15 * (q - p), p + 0.27 * (q - p), width=0.9)
        m = p + 0.21 * (q - p)
        out = m - np.array([0.5, 0.5])
        a.label(m, x, pos=float(np.degrees(np.arctan2(out[1], out[0]))), size="footnotesize")
    a.segment((XA, 0), (XA, 1), color="series1", width=1.3)
    a.segment((0, YB), (1, YB), color="series2", width=1.3, dash="dashed")
    a.label((XA, 1.0), "A'", pos="above", color="series1", size="footnotesize")
    a.label((1.0, YB), "B'", pos="right", color="series2", size="footnotesize")
    a.point((XA, YB), r=2.4)
    a.view(-0.2, 1.25, -0.2, 1.3)

    for rs in outline():
        draw_runs(b, rs, "ink", 0.9, hidden=None)
    draw_runs(b, runs([proj(point(*m)) for m in MERID], [visible(*m) for m in MERID]), "series1", 1.3)
    draw_runs(b, runs([proj(point(*l)) for l in LONG], [visible(*l) for l in LONG]), "series2", 1.3,
              hidden="dotted")
    b.point(proj(point(U0, V0)), r=2.4)
    b.label(proj(point(U0, -1.2)), "A'", pos="below", color="series1", size="footnotesize")
    b.label(proj(point(math.pi, 0.0)), "B'", pos="left", color="series2", size="footnotesize")
    b.view(-3.1, 3.1, -2.0, 2.0)
