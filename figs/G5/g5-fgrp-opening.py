"""G5, Chapter 2, fig:fgrp-opening. Three loops on a torus: a loop that shrinks, a meridian and a longitude.

The torus is P(u, v) = ((R + r cos v) cos u, (R + r cos v) sin u, r sin v) with R = 1 and r = 0.42, seen from the
direction E of azimuth -100 degrees and elevation 32 degrees, in orthographic projection onto the plane spanned by the
right vector A and the up vector B. The shaded region is the set of screen points whose ray meets the torus, found
column by column; the outline is the contour, where the normal is orthogonal to E, drawn where it is visible. A point
of a curve is visible when the ray from it towards the eye stays outside the solid torus, and the hidden parts of the
loops are dashed. The basepoint is x_0 = P(U0, V0). (a) The loop c(s) = P(U0 + 0.3 sin 2 pi s, V0 + 0.45 (1 - cos 2 pi s)).
(b) The meridian a(s) = P(U0, V0 + 2 pi s). (c) The longitude b(s) = P(U0 + 2 pi s, V0). The program checks that the
three loops lie on the torus and start and end at x_0, and that the basepoint is visible.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

R, r = 1.0, 0.42
AZ, EL = math.radians(-100), math.radians(32)
E = np.array([math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL)])
A = np.array([-math.sin(AZ), math.cos(AZ), 0.0])
B = np.cross(E, A)
U0, V0 = math.radians(-70), math.radians(70)


def P(u, v):
    return np.array([(R + r * math.cos(v)) * math.cos(u), (R + r * math.cos(v)) * math.sin(u), r * math.sin(v)])


def inside(p):
    """The implicit function of the solid torus, negative inside; p has shape (..., 3)."""
    return (np.hypot(p[..., 0], p[..., 1]) - R) ** 2 + p[..., 2] ** 2 - r * r


T = np.linspace(0.0, 3.0, 601)


def visible(p, n=None):
    q = p + (0.01 * n if n is not None else 0.0)
    ray = q[None, :] + (T[:, None] + 0.004) * E[None, :]
    return bool(np.all(inside(ray) > 0))


def screen(p):
    return np.array([p @ A, p @ B])


def shade():
    """The outline of the projected torus and of its hole, as two polygons in screen coordinates."""
    xs = np.linspace(-1.5, 1.5, 241)
    ys = np.linspace(-1.2, 1.2, 961)
    tt = np.linspace(-2.0, 2.0, 321)
    top, bot, htop, hbot = [], [], [], []
    for x in xs:
        pts = x * A[None, None, :] + ys[:, None, None] * B[None, None, :] + tt[None, :, None] * E[None, None, :]
        hit = np.any(inside(pts) < 0, axis=1)
        idx = np.nonzero(hit)[0]
        if len(idx) == 0:
            continue
        top.append((x, ys[idx[-1]]))
        bot.append((x, ys[idx[0]]))
        gaps = np.nonzero(np.diff(idx) > 1)[0]
        if len(gaps) == 1:
            g = gaps[0]
            hbot.append((x, ys[idx[g]]))
            htop.append((x, ys[idx[g + 1]]))
    return bot + top[::-1], hbot + htop[::-1]


def contour():
    """The visible runs of the contour, where the normal (cos v cos u, cos v sin u, sin v) is orthogonal to E."""
    runs = []
    for branch in (0.0, math.pi):
        run = []
        for u in np.linspace(0, 2 * math.pi, 361):
            a, b = math.cos(u) * E[0] + math.sin(u) * E[1], E[2]
            v = math.atan2(-a, b) + branch
            n = np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])
            p = P(u, v)
            if visible(p, n):
                run.append(screen(p))
            elif run:
                runs.append(run)
                run = []
        if run:
            runs.append(run)
    return runs


def runs_of(curve):
    """Split a curve on the torus into visible and hidden runs, each with one point of overlap."""
    out, cur, state = [], [], None
    for p in curve:
        u = math.atan2(p[1], p[0])
        w = math.hypot(p[0], p[1]) - R
        n = np.array([w * math.cos(u), w * math.sin(u), p[2]]) / r
        vis = visible(p, n)
        if state is None or vis == state:
            cur.append(screen(p))
        else:
            out.append((state, cur + [screen(p)]))
            cur = [screen(p)]
        state = vis
    out.append((state, cur))
    return out


S = np.linspace(0, 1, 241)
LOOPS = {
    "c": [P(U0 + 0.3 * math.sin(2 * math.pi * s), V0 + 0.45 * (1 - math.cos(2 * math.pi * s))) for s in S],
    "a": [P(U0, V0 + 2 * math.pi * s) for s in S],
    "b": [P(U0 + 2 * math.pi * s, V0) for s in S],
}
X0 = P(U0, V0)
for pts in LOOPS.values():
    assert np.allclose(pts[0], X0) and np.allclose(pts[-1], X0)
    assert max(abs(inside(p)) for p in pts) < 1e-12
N0 = np.array([math.cos(V0) * math.cos(U0), math.cos(V0) * math.sin(U0), math.sin(V0)])
assert visible(X0, N0)

OUTER, HOLE = shade()
CONTOUR = contour()
assert len(HOLE) > 20

ALT = ("Three pictures of the same torus, a doughnut seen from above and in front. In each a point x_0 on the upper "
       "front of the surface. On the left a small loop c that starts and ends at x_0. In the middle a loop a that "
       "goes once round the tube, with its back half dashed. On the right a loop b that goes once round the hole, on "
       "the upper side of the surface, where all of it is in view.")


def torus(c):
    c.path(OUTER, color=None, fill=tint("accent", 0.85), closed=True)
    c.path(HOLE, color=None, fill="white", closed=True)
    for run in CONTOUR:
        c.path(run, color="ink", width=0.7)


def loop(c, name, at, pos):
    for vis, run in runs_of(LOOPS[name]):
        c.path(run, color="accent", width=1.2 if vis else 0.6, dash="solid" if vis else "dashed")
    pts = [screen(p) for p in LOOPS[name]]
    i = int(at * (len(pts) - 1))
    c.arrow(pts[i], pts[i + 1], color="accent", width=1.0)
    c.label(pts[i], name, pos=pos, halo=True)
    c.point(screen(X0), "x_0", pos="below left", r=1.6, halo=True)


@figure("g5-fgrp-opening", size=(FULL * 0.95, 1.45), panels=3, alt=ALT)
def plot(a, b, c):
    for cv in (a, b, c):
        torus(cv)
    loop(a, "c", 0.5, "above left")
    loop(b, "a", 0.78, "right")
    loop(c, "b", 0.12, "above left")
