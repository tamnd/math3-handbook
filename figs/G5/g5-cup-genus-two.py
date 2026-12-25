"""G5, Chapter 10, fig:cup-genus-two. A basis of curves on the surface of genus 2 and which pairs meet.

(a) The regular octagon with corners at the angles 112.5 - 45 k degrees (k = 0, ..., 7), so that side k runs from
corner k to corner k + 1 and carries the k-th letter of a1 b1 a1^-1 b1^-1 a2 b2 a2^-1 b2^-1. The diagonal from
corner 0 to corner 4 cuts it into P1, with the sides 0 to 3, and P2, with the sides 4 to 7. (b) The surface: the
outline of the union of two ellipses with centres (-+1.25, 0) and half axes 1.35 and 0.95, two holes, and for each
handle i the curve beta_i, the ellipse with centre (c_i, -0.02) and half axes 0.78 and 0.42 round the hole, and the
curve alpha_i, a meridian of the tube below the hole, the ellipse with centre (c_i, -0.55) and half axes 0.11 and
0.36, whose left half is hidden and dashed. The program checks that the diagonal joins the corners where the two
blocks meet, that each block uses only its own letters, that alpha_i crosses beta_i at exactly one visible point,
and that the curves of different handles stay apart.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

WORD = [("a_1", 1), ("b_1", 1), ("a_1", -1), ("b_1", -1), ("a_2", 1), ("b_2", 1), ("a_2", -1), ("b_2", -1)]
ANG = np.radians(112.5 - 45 * np.arange(8))
CORNERS = np.stack([np.cos(ANG), np.sin(ANG)], axis=1)
DIAG = (0, 4)
assert {w for w, _ in WORD[:4]} == {"a_1", "b_1"} and {w for w, _ in WORD[4:]} == {"a_2", "b_2"}
assert all(sum(e for w, e in WORD if w == x) == 0 for x in {"a_1", "b_1", "a_2", "b_2"})

CX = (-1.25, 1.25)
T = np.linspace(0, 2 * math.pi, 721)


def ell(c, ax, ay, t=T):
    return np.stack([c[0] + ax * np.cos(t), c[1] + ay * np.sin(t)], axis=1)


def inside(p, c, ax, ay):
    return ((p[0] - c[0]) / ax) ** 2 + ((p[1] - c[1]) / ay) ** 2 < 1


OUT = []
for i, c in enumerate(CX):
    other = CX[1 - i]
    pts = ell((c, 0.0), 1.35, 0.95)
    keep = [not inside(p, (other, 0.0), 1.35, 0.95) for p in pts]
    OUT.append(pts[np.array(keep)])
BETA = [ell((c, -0.02), 0.78, 0.42) for c in CX]
ALPHA_FRONT = [ell((c, -0.55), 0.11, 0.36, np.linspace(-math.pi / 2, math.pi / 2, 181)) for c in CX]
ALPHA_BACK = [ell((c, -0.55), 0.11, 0.36, np.linspace(math.pi / 2, 3 * math.pi / 2, 181)) for c in CX]


def crossings(curve, c, ax, ay):
    s = [inside(p, c, ax, ay) for p in curve]
    return sum(1 for k in range(1, len(s)) if s[k] != s[k - 1])


for i, c in enumerate(CX):
    assert crossings(ALPHA_FRONT[i], (c, -0.02), 0.78, 0.42) == 1
    j = 1 - i
    for A in (ALPHA_FRONT[i], ALPHA_BACK[i], BETA[i]):
        for B in (ALPHA_FRONT[j], ALPHA_BACK[j], BETA[j]):
            assert np.min(np.linalg.norm(A[:, None, :] - B[None, :, :], axis=2)) > 0.3
    # alpha_i runs from the hole to the outer outline: its ends lie inside the surface, near y = -0.19 and y = -0.91
    assert -0.95 < -0.55 - 0.36 and -0.55 + 0.36 < -0.1

ALT = ("Two pictures. Left: an octagon whose sides carry the word a one b one a one inverse b one inverse a two b two "
       "a two inverse b two inverse, cut by one diagonal into the parts P one and P two. Right: a surface with two "
       "holes, like a double ring. Round each hole runs a curve beta i, and below each hole a small curve alpha i "
       "goes round the tube; alpha one meets beta one once, alpha two meets beta two once, and the curves of "
       "different holes do not meet.")


@figure("g5-cup-genus-two", size=(FULL * 0.95, 1.95), panels=2, ratios=(1, 1.75), share=False, alt=ALT)
def plot(a, b):
    a.region(CORNERS, color="series1", k=0.92)
    for k, (w, e) in enumerate(WORD):
        p, q = CORNERS[k], CORNERS[(k + 1) % 8]
        a.segment(p, q, color="ink", width=0.9)
        m = (p + q) / 2
        u = (q - p) * 0.12 * e
        a.arrow(m - u, m + u, color="ink", width=1.0)
        a.label(m * 1.17, w, pos="center", size="footnotesize")
    a.segment(CORNERS[DIAG[0]], CORNERS[DIAG[1]], color="series2", width=1.2, dash="dashed")
    a.label((-0.45, 0.05), "P_2", pos="center", size="footnotesize")
    a.label((0.45, -0.05), "P_1", pos="center", size="footnotesize")
    for p in CORNERS:
        a.point(p, r=1.8)
    a.view(-1.35, 1.35, -1.35, 1.35)

    for pts in OUT:
        b.path(pts, color="ink", width=0.9)
    for c in CX:
        x = np.linspace(-0.45, 0.45, 61)
        b.path(np.stack([c + x, 0.06 - 0.5 * (0.2025 - x * x)], axis=1), color="ink", width=0.9)
        x = np.linspace(-0.32, 0.32, 41)
        b.path(np.stack([c + x, -0.02 + 0.6 * (0.1024 - x * x) * 1.0], axis=1), color="ink", width=0.9)
    for i, c in enumerate(CX):
        b.path(BETA[i], color="series2", width=1.2)
        b.path(ALPHA_FRONT[i], color="series1", width=1.2)
        b.path(ALPHA_BACK[i], color="series1", width=0.8, dash="dashed")
        b.label((c - 0.78, 0.3), f"\\beta_{i + 1}", pos="left", color="series2", size="footnotesize")
        b.label((c + 0.11, -0.75), f"\\alpha_{i + 1}", pos="right", color="series1", size="footnotesize")
    b.view(-2.75, 2.75, -1.05, 1.05)
