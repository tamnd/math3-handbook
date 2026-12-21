"""G5, Chapter 10, fig:cup-opening. The torus beside the wedge of two circles and a sphere.

(a) The torus of revolution ((R + r cos v) cos u, (R + r cos v) sin u, r sin v) with R = 2 and r = 0.75, seen by an
orthographic camera from (0, -cos e, sin e) with e = 28 degrees, with the meridian a (u = u0 = -pi/2 + 0.45) and the
longitude b (v = v0 = 0.9), which meet in one point. Hidden parts are dashed. (b) The wedge W: the circles a and b
as the petals r = 1.5 cos(2 s), |s| <= pi/4, at the angles 135 and 225 degrees from the base point x0 = (0, 0), and
the sphere of radius 1.2 with centre (1.2, 0), drawn as its outline and its equator, an ellipse with the half axes
1.2 and 0.33, whose back half is dashed. The program checks that the meridian and the longitude meet in one point,
which is visible, that the outline points of the torus have normals orthogonal to the camera direction, and that
the three pieces of W meet only at x0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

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



PETAL = np.linspace(-math.pi / 4, math.pi / 4, 181)


def petal(theta):
    """The loop r = 1.5 cos(2 s), |s| <= pi/4, turned to the direction theta: it leaves x0 and comes back."""
    r = 1.5 * np.cos(2 * PETAL)
    return np.stack([r * np.cos(PETAL + theta), r * np.sin(PETAL + theta)], axis=1)


PA, PB = petal(math.radians(135)), petal(math.radians(225))
CS, RS = np.array([1.2, 0.0]), 1.2
ANG = np.linspace(0, 2 * math.pi, 720, endpoint=False)
# the petals fill the angles 90..180 and 180..270 degrees, and the sphere the angles -90..90, so they meet only at x0
for P in (PA, PB):
    inner = P[1:-1]
    assert np.all(np.linalg.norm(inner - CS, axis=1) > RS)
dirs_a = np.degrees(np.arctan2(PA[1:-1, 1], PA[1:-1, 0])) % 360
dirs_b = np.degrees(np.arctan2(PB[1:-1, 1], PB[1:-1, 0])) % 360
assert dirs_a.max() < dirs_b.min()

ALT = ("Two pictures. Left: a torus seen from a little above, with a small circle a round the tube and a long circle "
       "b round the hole, meeting in one dot. Right: two circles a and b and a sphere, all three touching at one "
       "point x zero; the sphere carries a dashed equator.")


@figure("g5-cup-opening", size=(FULL * 0.92, 1.9), panels=2, ratios=(1.55, 1), share=False, alt=ALT)
def plot(a, b):
    for rs in outline():
        draw_runs(a, rs, "ink", 0.9, hidden=None)
    draw_runs(a, runs([proj(point(*m)) for m in MERID], [visible(*m) for m in MERID]), "series1", 1.3)
    draw_runs(a, runs([proj(point(*l)) for l in LONG], [visible(*l) for l in LONG]), "series2", 1.3,
              hidden="dotted")
    a.point(proj(point(U0, V0)), r=2.2)
    a.label(proj(point(U0, -1.2)), "a", pos="below", color="series1", size="footnotesize")
    a.label(proj(point(math.pi, 0.0)), "b", pos="left", color="series2", size="footnotesize")
    a.view(-3.1, 3.1, -2.0, 2.0)

    b.path(PA, color="series1", width=1.3)
    b.path(PB, color="series2", width=1.3)
    b.circle(CS, RS, color="ink", width=0.9)
    front = np.stack([CS[0] + RS * np.cos(ANG[360:]), 0.33 * np.sin(ANG[360:])], axis=1)
    back = np.stack([CS[0] + RS * np.cos(ANG[:361]), 0.33 * np.sin(ANG[:361])], axis=1)
    b.path(front, color="muted", width=0.7)
    b.path(back, color="muted", width=0.6, dash="dashed")
    b.point((0, 0), "x_0", pos="below right", r=2.0, size="footnotesize", halo=True)
    b.label(PA[90], "a", pos="left", color="series1", size="footnotesize")
    b.label(PB[90], "b", pos="left", color="series2", size="footnotesize")
    b.label(CS + np.array([0.0, 0.62]), "S^2", pos="center", size="footnotesize")
    b.view(-1.25, 2.6, -1.45, 1.45)
