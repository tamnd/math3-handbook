"""G5, Chapter 7, fig:exc-mv-torus. The torus as the union of two open cylinders U and V.

The torus of revolution has the points ((R + r cos v) cos u, (R + r cos v) sin u, r sin v) with R = 2 and r = 0.75.
An orthographic camera looks from v_c = (0, -cos e, sin e) with e = 28 degrees; the screen axes are (1, 0, 0) and
(0, sin e, cos e). The outer circle is v = 0 and the inner circle is v = pi, so U is the torus minus the inner
circle and V the torus minus the outer circle. Their overlap is the top half 0 < v < pi and the bottom half
pi < v < 2 pi, with the core circles alpha (v = pi/2) and beta (v = 3 pi/2). The outline is the set where the
normal is orthogonal to v_c. A point of a curve counts as visible when its normal faces the camera and the ray
from it to the camera does not meet the solid torus; hidden parts are dashed or left out. In (b) the removed circles are dashed. The program checks that
the camera frame is orthonormal, that the sample points lie on the torus, that the outline points have normals
orthogonal to v_c, and that alpha is visible at the front while beta is hidden there.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R, RT = 2.0, 0.75
E = math.radians(28)
VC = np.array([0.0, -math.cos(E), math.sin(E)])
SX = np.array([1.0, 0.0, 0.0])
SY = np.array([0.0, math.sin(E), math.cos(E)])
assert abs(VC @ SX) < 1e-12 and abs(VC @ SY) < 1e-12 and abs(SX @ SY) < 1e-12 and abs(SY @ SY - 1) < 1e-12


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
    """Split a closed sampled curve into maximal runs of equal visibility."""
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


US = np.linspace(0, 2 * math.pi, 240, endpoint=False)


def circle_v(v):
    pts = [proj(point(u, v)) for u in US]
    return runs(pts, [visible(u, v) for u in US])


def outline():
    """The two branches tan v = sin u cos e / sin e of the outline, with visibility."""
    out = []
    for shift in (0.0, math.pi):
        vs = [math.atan2(math.sin(u) * math.cos(E), math.sin(E)) + shift for u in US]
        for u, v in zip(US, vs):
            assert abs(normal(u, v) @ VC) < 1e-9 and abs(math.hypot(*point(u, v)[:2]) - R - RT * math.cos(v)) < 1e-12
        out.append(runs([proj(point(u, v)) for u, v in zip(US, vs)], [visible(u, v) for u, v in zip(US, vs)]))
    return out


FRONT = -math.pi / 2
assert visible(FRONT, math.pi / 2) and not visible(FRONT, 3 * math.pi / 2)
assert visible(FRONT, 0.0) and visible(math.pi / 2, math.pi)

ALT = ("Two pictures of a torus, a ring, seen from a little above. In the first, the outer circle round the widest "
       "part of the ring is marked as the complement of V, and the inner circle round the hole is marked as the "
       "complement of U. In the second, these two circles are dashed and removed, and two coloured circles alpha and "
       "beta run round the top and the bottom of the ring; the bottom one is hidden and dashed.")


def draw_runs(c, rs, color, width, hidden="dashed", shown="solid"):
    for vis, pts in rs:
        if len(pts) < 2:
            continue
        if vis:
            c.path(pts, color=color, width=width, dash=shown)
        elif hidden:
            c.path(pts, color=color, width=width * 0.7, dash=hidden)


def body(c):
    c.view(-3.0, 3.0, -1.75, 1.75)
    for rs in outline():
        draw_runs(c, rs, "ink", 0.9, hidden=None)


@figure("g5-exc-mv-torus", size=(FULL, 1.6), panels=2, alt=ALT)
def plot(a, b):
    body(a)
    draw_runs(a, circle_v(0.0), "accent", 1.1)
    draw_runs(a, circle_v(math.pi), "accent", 1.1)
    a.label(proj(point(FRONT, 0.0)), "T^2 \\setminus V", pos="below", size="footnotesize", gap=11)
    a.label(proj(point(math.pi / 2, math.pi)), "T^2 \\setminus U", pos="above", size="footnotesize")
    a.label((-3.0, 1.55), "(a)", pos="right", math=False)
    body(b)
    draw_runs(b, circle_v(0.0), "muted", 0.7, hidden=None, shown="dashed")
    draw_runs(b, circle_v(math.pi), "muted", 0.7, hidden=None, shown="dashed")
    draw_runs(b, circle_v(math.pi / 2), "accent", 1.3)
    draw_runs(b, circle_v(3 * math.pi / 2), "accent", 1.3)
    b.label(proj(point(FRONT + 0.5, math.pi / 2)), "\\alpha", pos="above", color="accent", halo=True)
    b.label(proj(point(FRONT - 0.5, 3 * math.pi / 2)), "\\beta", pos="below", color="accent", halo=True)
    b.label((-3.0, 1.55), "(b)", pos="right", math=False)
