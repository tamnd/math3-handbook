"""G6, Chapter 1, fig:rsurf-log-helix. The surface of log z over an annulus, drawn as a helicoid in space.

The surface is the set of points (r cos s, r sin s, K s) for 1/4 <= r <= 1 and -2 pi <= s <= 4 pi: the point w = log r
+ i s of the surface lies over z = e^w, at the height Im w = s. The height is drawn at the scale K = 0.1, so that the
three floors are apart in the picture; the scale on the left gives the true values -2 pi, 0, 2 pi and 4 pi of Im w.
The accent path is s -> (0.62 cos s, 0.62 sin s, K s) for 0 <= s <= 2 pi, once round 0, and a dotted segment joins its
ends, which lie one above the other. The surface is cut into small quadrilaterals drawn from back to front, tinted
lighter on the side that faces the eye and darker at the back; a part of a curve that a nearer quadrilateral covers
is dashed. The program checks that e^w = z at the points drawn, that the path ends over its starting point z with
Im w larger by 2 pi, and that no two points of the surface over one z have the same height, so no turn returns to
the starting sheet.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, Camera, figure, tint

K = 0.1
AZ, EL = -58, 17
CAM = Camera(AZ, EL)
R0, R1 = 0.25, 1.0
S0, S1 = -2 * math.pi, 4 * math.pi
RP = 0.62          # the radius of the accent path


def P(r, s):
    return np.array([r * math.cos(s), r * math.sin(s), K * s])


for r in (R0, 0.5, R1):
    for s in np.linspace(S0, S1, 25):
        w = complex(math.log(r), s)
        p = P(r, s)
        assert abs(cmath.exp(w) - complex(p[0], p[1])) < 1e-12 and abs(p[2] - K * w.imag) < 1e-12
a, b = P(RP, 0.0), P(RP, 2 * math.pi)
assert np.allclose(a[:2], b[:2]) and abs((b[2] - a[2]) / K - 2 * math.pi) < 1e-12
# over one z the heights are s + 2 pi k: distinct, so a turn never comes back to its sheet
heights = [K * (0.3 + 2 * math.pi * k) for k in (-1, 0, 1)]
assert len(set(round(h, 9) for h in heights)) == 3 and all(h2 - h1 > 0.6 for h1, h2 in zip(heights, heights[1:]))

NR, NS = 4, 156
RS = np.linspace(R0, R1, NR + 1)
SS = np.linspace(S0, S1, NS + 1)
FACES = [np.array([P(RS[i], SS[j]), P(RS[i + 1], SS[j]), P(RS[i + 1], SS[j + 1]), P(RS[i], SS[j + 1])])
         for i in range(NR) for j in range(NS)]
TRI = np.array([q[[0, 1, 2]] for q in FACES] + [q[[0, 2, 3]] for q in FACES])
T2, TD = CAM.project(TRI), CAM.depth(TRI)
LEFT = -1.45 * CAM.right       # the foot of the scale of heights

ALT = ("A helicoid in space, like a spiral ramp with a hole round its vertical axis, making three full turns. "
       "A scale on the left marks the heights minus 2 pi, 0, 2 pi and 4 pi, one turn apart. A thick accent curve on "
       "the ramp starts at a dot at height 0, turns once round the axis and ends at a dot at height 2 pi, straight "
       "above its start; a dotted vertical segment joins the two dots.")


def hidden(p, eps=0.02):
    """True when a triangle of the surface is in front of the point p."""
    q, d = CAM.project(p), CAM.depth(p)
    a, b, c = T2[:, 0], T2[:, 1], T2[:, 2]
    v0, v1, v2 = b - a, c - a, q - a
    den = v0[:, 0] * v1[:, 1] - v1[:, 0] * v0[:, 1]
    ok = np.abs(den) > 1e-12
    den = np.where(ok, den, 1.0)
    l1 = (v2[:, 0] * v1[:, 1] - v1[:, 0] * v2[:, 1]) / den
    l2 = (v0[:, 0] * v2[:, 1] - v2[:, 0] * v0[:, 1]) / den
    l0 = 1 - l1 - l2
    inside = ok & (l0 >= -1e-9) & (l1 >= -1e-9) & (l2 >= -1e-9)
    dz = l0 * TD[:, 0] + l1 * TD[:, 1] + l2 * TD[:, 2]
    return bool(np.any(inside & (dz > d + eps)))


def draw_curve(c, pts, color, width, show_hidden=True, dash="solid"):
    """The curve, drawn where it can be seen, and dashed and thin where the surface covers it."""
    flags = [hidden(p) for p in pts]
    run, state = [pts[0]], flags[0]

    def out(run, state):
        if len(run) > 1 and (not state or show_hidden):
            c.path(run, color=color, width=width * (0.55 if state else 1), dash="dashed" if state else dash)

    for p, f in zip(pts[1:], flags[1:]):
        run.append(p)
        if f != state:
            out(run, state)
            run, state = [p], f
    out(run, state)


@figure("g6-rsurf-log-helix", size=(FULL * 0.6, 3.3), view=(AZ, EL), alt=ALT)
def plot(c):
    order = sorted(FACES, key=lambda q: float(CAM.depth(q.mean(axis=0))))
    for q in order:
        m = q.mean(axis=0)
        front = (m[0] * CAM.eye[0] + m[1] * CAM.eye[1]) / math.hypot(m[0], m[1])
        col = tint("accent", 0.42 + 0.4 * (0.5 + 0.5 * front))
        c.path(q, color=col, width=0.25, closed=True, fill=col, layer=1)
    for r in (R0, R1):
        draw_curve(c, [P(r, s) for s in np.linspace(S0, S1, 721)], "ink", 0.55, show_hidden=False)
    for s in (S0, S1):
        draw_curve(c, [P(r, s) for r in np.linspace(R0, R1, 9)], "ink", 0.55, show_hidden=False)
    path = [P(RP, s) for s in np.linspace(0, 2 * math.pi, 241)]
    draw_curve(c, path, "accent", 1.6)
    draw_curve(c, [P(RP, 0) + np.array([0, 0, K * 2 * math.pi * t]) for t in np.linspace(0, 1, 41)], "ink", 0.7,
               dash="dotted")
    c.arrow(P(RP, 1.05 * math.pi), P(RP, 1.15 * math.pi), color="accent", width=1.2)
    c.point(path[0], r=1.8)
    c.point(path[-1], r=1.8)
    # the scale of heights
    c.path([LEFT + np.array([0, 0, K * S0]), LEFT + np.array([0, 0, K * S1 + 0.15])], color="ink", width=0.5,
           arrow="->")
    for s, lab in ((S0, r"-2\pi"), (0, "0"), (2 * math.pi, r"2\pi"), (S1, r"4\pi")):
        p = LEFT + np.array([0, 0, K * s])
        c.tick(CAM.project(p), (1, 0))
        c.label(p, lab, pos="left", size="footnotesize")
    c.label(LEFT + np.array([0, 0, K * S1 + 0.15]), r"\operatorname{Im} w", pos="above", size="footnotesize")
