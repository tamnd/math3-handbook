"""T4, Chapter 8, fig:ctor-torus.

Left: a period parallelogram with sides w1 = 2 and w2 = 0.7 + 1.4i (any basis would do). The sides parallel to w1
carry one arrow, the sides parallel to w2 carry two. Middle: gluing the one-arrow sides gives a cylinder; the glued
side is the seam along it, and the two-arrow sides are its end circles. Right: gluing the ends gives the torus
((R + r cos v) cos u, (R + r cos v) sin u, r sin v) of eq:surf-torus, with R = 2 and r = 0.75, seen from azimuth -60
and elevation 32 degrees. The circle v = 0 (the image of Im z = 0 under
u = 2 pi s, v = 2 pi t) comes from the one-arrow sides and the circle u = u0 from the two-arrow
sides; they meet once.

The method: the program projects the surfaces with the camera of the library and hides each sample point that is
behind the surface, by marching from the point toward the eye and testing the implicit equation of the torus (or of
the cylinder). The outline is the set of points where the normal is orthogonal to the direction of the eye.
"""

import math

import numpy as np

from mhb.figlib import FULL, Camera, figure

CAM = Camera(-60, 32)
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


# the outline really has the normal orthogonal to the eye
for u in (0.3, 2.0, 4.1):
    A = math.cos(u) * EYE[0] + math.sin(u) * EYE[1]
    v = math.atan2(A, -EYE[2])
    assert abs(tnormal(u, v) @ EYE) < 1e-12
U0 = math.radians(-60 + 55)
S = np.linspace(0, 2 * math.pi, 241)
LONG = [(u, 0.0) for u in S]
MERID = [(U0, v) for v in S]
# the two circles meet once, at (u0, 0)
assert sum(1 for u, v in LONG if abs(u - U0) < 1e-9) <= 1
W1, W2 = np.array([2.0, 0.0]), np.array([0.7, 1.4])

ALT = ("Three panels. Left: a parallelogram; its bottom and top sides carry one solid arrow each, its left and right "
       "sides two dashed arrows each. Middle: a cylinder lying on its side, with a solid line along it and dashed "
       "circles at its two ends. Right: a torus in space with a solid circle round its outside and a dashed circle "
       "round its tube, meeting at one point.")


def side_arrows(c, p, q, n, color, dash):
    p, q = np.asarray(p), np.asarray(q)
    c.segment(p, q, color=color, width=1.4, dash=dash)
    d = (q - p) / np.linalg.norm(q - p)
    for k in range(n):
        m = (p + q) / 2 + (k - (n - 1) / 2) * 0.22 * d
        c.arrow(m - 0.12 * d, m + 0.12 * d, color=color, width=1.0)


@figure("t4-ctor-torus", size=(FULL, 1.9), panels=3, share=False, ratios=(1, 1.15, 1.35), alt=ALT)
def gluing(a, b, c):
    O = np.zeros(2)
    a.view(-0.4, 3.1, -0.3, 1.8)
    a.region([O, W1, W1 + W2, W2], color="muted", k=0.92)
    side_arrows(a, O, W1, 1, "series1", "solid")
    side_arrows(a, W2, W1 + W2, 1, "series1", "solid")
    side_arrows(a, O, W2, 2, "series2", "dashed")
    side_arrows(a, W1, W1 + W2, 2, "series2", "dashed")
    a.label(W1 / 2, r"\omega_1", pos="below", gap=4)
    a.label(W2 / 2, r"\omega_2", pos="left", gap=5)
    a.caption = "the parallelogram"

    # the cylinder: axis along the x-axis of space, radius rc, length L, under the same camera
    rc, L = 0.75, 3.2

    def cyl(x, t):
        return np.array([x - L / 2, rc * math.cos(t), rc * math.sin(t)])

    def inside_cyl(q):
        return abs(q[0]) < L / 2 and q[1] ** 2 + q[2] ** 2 < rc * rc - 1e-9

    tt = np.linspace(0, 2 * math.pi, 241)
    for x in (0.0, L):
        pts = [cyl(x, t) for t in tt]
        ns = [np.array([0.0, math.cos(t), math.sin(t)]) for t in tt]
        for h, run in runs(pts, inside_cyl, ns):
            b.path(run, color="muted" if h else "series2", width=0.5 if h else 1.4, dash="dashed")
    for sign in (1, -1):
        # outline lines: normal (0, cos t, sin t) orthogonal to the eye
        t = math.atan2(sign * EYE[1], -sign * EYE[2])
        b.path([tuple(CAM.project(cyl(0, t))), tuple(CAM.project(cyl(L, t)))], color="ink", width=0.8)
    t0 = math.atan2(EYE[2], EYE[1]) + 0.35
    b.path([tuple(CAM.project(cyl(0, t0))), tuple(CAM.project(cyl(L, t0)))], color="series1", width=1.4)
    b.caption = "a cylinder"

    draw_torus(c, [(LONG, "series1", "solid"), (MERID, "series2", "dashed")])
    c.caption = "a torus"
