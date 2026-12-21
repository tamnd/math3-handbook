"""G5, Chapter 3, fig:svk-trefoil. The trefoil on a torus, and the same curve on the square of the torus.

(a) The torus of the radii R = 1 and r = 0.42 round the vertical axis, seen from above. The knot is the curve
t -> ((R + r cos 3t) cos 2t, (R + r cos 3t) sin 2t, r sin 3t): it goes twice round the axis and three times round the
core circle C_2 of radius R, drawn dashed. The shaded ring R - r <= |p| <= R + r is the shadow of the solid torus T_2.
The axis C_1 is seen end on, as the dot in the centre. At each crossing of the shadow of the knot the lower strand is
cut. (b) The square [0, 2 pi]^2 of the angles (theta_1, theta_2) of the torus, scaled to the unit square: the knot k
is the line theta -> (2 theta, 3 theta) and k' is theta -> (2 theta + pi, 3 theta). The program finds the crossings of
the shadow in (a) and checks that there are 3, each with one strand above the other, and checks that k and k' do not
meet on the torus: a common point would need 2 s = 2 t + pi and 3 s = 3 t mod 2 pi, so s - t would be a multiple of
2 pi / 3 and an odd multiple of pi / 2, and no number is both.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure

R, r = 1.0, 0.42
NS = 1200
T = np.linspace(0, 2 * np.pi, NS + 1)


def knot(t):
    return np.array([(R + r * np.cos(3 * t)) * np.cos(2 * t), (R + r * np.cos(3 * t)) * np.sin(2 * t), r * np.sin(3 * t)])


PTS = np.array([knot(t) for t in T])


def seg_cross(p1, p2, p3, p4):
    """The parameters (u, v) where the segments p1 p2 and p3 p4 of the plane cross, or None."""
    d1, d2 = p2 - p1, p4 - p3
    den = d1[0] * d2[1] - d1[1] * d2[0]
    if abs(den) < 1e-14:
        return None
    w = p3 - p1
    u = (w[0] * d2[1] - w[1] * d2[0]) / den
    v = (w[0] * d1[1] - w[1] * d1[0]) / den
    return (u, v) if 0 <= u < 1 and 0 <= v < 1 else None


CROSS = []   # (index of the lower segment, the crossing point)
for i, j in itertools.combinations(range(NS), 2):
    if j - i < 3 or (i == 0 and j > NS - 3):
        continue
    a, b, c, d = PTS[i, :2], PTS[i + 1, :2], PTS[j, :2], PTS[j + 1, :2]
    if max(a[0], b[0]) < min(c[0], d[0]) or max(c[0], d[0]) < min(a[0], b[0]):
        continue
    if max(a[1], b[1]) < min(c[1], d[1]) or max(c[1], d[1]) < min(a[1], b[1]):
        continue
    uv = seg_cross(a, b, c, d)
    if uv:
        u, v = uv
        zi = PTS[i, 2] + u * (PTS[i + 1, 2] - PTS[i, 2])
        zj = PTS[j, 2] + v * (PTS[j + 1, 2] - PTS[j, 2])
        assert abs(zi - zj) > 0.1
        CROSS.append((i if zi < zj else j, a + u * (b - a)))
assert len(CROSS) == 3

# k and k' on the torus: no common point (see the docstring); check on a fine sample too.
s = np.linspace(0, 2 * np.pi, 721)
K = np.stack([2 * s, 3 * s], axis=1) % (2 * np.pi)
Kp = np.stack([2 * s + np.pi, 3 * s], axis=1) % (2 * np.pi)
diff = np.abs(K[:, None, :] - Kp[None, :, :])
diff = np.minimum(diff, 2 * np.pi - diff)
assert np.min(np.max(diff, axis=2)) > 0.3

# The label of C_2 goes on the core circle where the shadow of the knot is farthest away.
_ang = np.radians(np.arange(0, 360, 2))
_cand = np.stack([R * np.cos(_ang), R * np.sin(_ang)], axis=1)
_dist = np.min(np.linalg.norm(_cand[:, None, :] - PTS[None, :, :2], axis=2), axis=1)
C2_AT = _cand[int(np.argmax(_dist))]
assert np.max(_dist) > 0.1

ALT = ("Two pictures. On the left a shaded ring seen from above with a dashed circle along its middle and a dot in the "
       "centre. A knotted curve winds round the ring: it goes twice round the centre and three times round the "
       "dashed circle, with three crossings where one strand passes under the other. On the right a square with "
       "parallel line segments of slope three halves, solid for the knot k and dashed for the curve k prime between "
       "them.")


def torus_lines(c, shift, **kw):
    """The line theta -> (2 theta + shift, 3 theta) on the unit square, cut at the sides."""
    pieces, cur = [], []
    for t in np.linspace(0, 1, 2401):
        p = ((2 * t + shift) % 1.0, (3 * t) % 1.0)
        if cur and (abs(p[0] - cur[-1][0]) > 0.5 or abs(p[1] - cur[-1][1]) > 0.5):
            pieces.append(cur)
            cur = []
        cur.append(p)
    pieces.append(cur)
    for pc in pieces:
        if len(pc) > 1:
            c.path(pc, **kw)


@figure("g5-svk-trefoil", size=(FULL * 0.85, 2.1), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def plot(a, b):
    t = np.linspace(0, 2 * np.pi, 145)[:-1]
    outer = np.stack([(R + r) * np.cos(t), (R + r) * np.sin(t)], axis=1)
    inner = np.stack([(R - r) * np.cos(t), (R - r) * np.sin(t)], axis=1)[::-1]
    a.region(np.vstack([outer, outer[:1], inner[-1:], inner]), color="accent")
    a.circle((0, 0), R + r, color="muted", width=0.5)
    a.circle((0, 0), R - r, color="muted", width=0.5)
    a.circle((0, 0), R, color="muted", width=0.7, dash="dashed")
    gaps = set()
    for i, _ in CROSS:
        gaps.update(range(i - 12, i + 13))
    cur = []
    for k in range(NS + 1):
        if k % NS in gaps or (k - NS) in gaps:
            if len(cur) > 1:
                a.curve(cur, color="ink", width=1.3)
            cur = []
        else:
            cur.append(PTS[k, :2])
    if len(cur) > 1:
        a.curve(cur, color="ink", width=1.3)
    a.point((0, 0), "C_1", pos="below", r=1.8, size="footnotesize")
    a.label(C2_AT, "C_2", pos="center", size="footnotesize", color="muted", halo=True)
    a.label((-0.8 * (R + r), 0.8 * (R + r)), "T_2", pos="center", size="footnotesize", color="accent")

    b.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="accent")
    b.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8)
    torus_lines(b, 0.0, color="ink", width=1.2)
    torus_lines(b, 0.5, color="ink", width=0.8, dash="dashed")
    b.label((0.5, 0), r"\theta_1", pos="below", size="footnotesize")
    b.label((0, 0.5), r"\theta_2", pos="left", size="footnotesize")
    b.label((2 / 3, 1), "k", pos="above", size="footnotesize")
    b.label((0.5, 1), "k'", pos="above", size="footnotesize")
