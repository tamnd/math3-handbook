"""F1, Chapter 7, fig:dominoes. Induction as a row of falling dominoes.

Domino n stands for the statement P(n). The first push is the base case, and the rule "if domino k falls, it knocks
over domino k + 1" is the inductive step. The method: the dominoes have height H, width W and a gap G between them.
The program tips the first three dominoes about their bottom right corners. The last tipped domino rests its top
right corner on the left face of the upright domino after it, so sin(t) = G / H. Each earlier domino rests its top
right corner on the left face of the tipped domino after it; the program finds its angle by bisection and checks
the contact to 1e-9.
"""

import math

import numpy as np

from mhb.figlib import figure

H, W, G = 1.0, 0.13, 0.3
N = 9            # dominoes 0 to 8
TIPPED = 3       # dominoes 0, 1, 2 are falling
STEP = W + G


def corners(k, t):
    """The four corners of domino k tipped by the angle t to the right about its bottom right corner."""
    px = k * STEP + W
    s, co = math.sin(t), math.cos(t)
    up = np.array([s, co])             # along the domino, from the bottom
    left = np.array([-co, s])          # across it, toward its left face
    p = np.array([px, 0.0])
    return [p + W * left, p, p + H * up, p + H * up + W * left]   # bottom left, bottom right, top right, top left


def left_face_gap(k, t, nxt):
    """The signed distance from the top right corner of domino k to the left face of domino k + 1 (angle nxt):
    positive when the corner is still to the left of the face."""
    q = corners(k, t)[2]
    bl, _, _, tl = corners(k + 1, nxt)
    d = tl - bl
    n = np.array([d[1], -d[0]]) / np.linalg.norm(d)      # the normal that points out of the face, to the left
    return float(np.dot(q - bl, -n))


ANGLES = [0.0] * N
ANGLES[TIPPED - 1] = math.asin(G / H)
for k in range(TIPPED - 2, -1, -1):
    lo, hi = 0.0, math.pi / 2
    for _ in range(200):
        mid = (lo + hi) / 2
        if left_face_gap(k, mid, ANGLES[k + 1]) < 0:
            hi = mid
        else:
            lo = mid
    ANGLES[k] = (lo + hi) / 2
for k in range(TIPPED):
    assert abs(left_face_gap(k, ANGLES[k], ANGLES[k + 1])) < 1e-9
assert ANGLES[0] > ANGLES[1] > ANGLES[2] > 0

ALT = ("A row of nine dominoes numbered 0 to 8 standing on a line. An arrow pushes domino 0. Dominoes 0, 1 and 2 "
       "are falling to the right, each resting on the next one, and they are shaded; dominoes 3 to 8 still stand.")


@figure("f1-dominoes", size=(4.25, 1.55), alt=ALT)
def dominoes(c):
    c.segment((-0.45, 0), (N * STEP + 0.1, 0), color="muted", width=0.5)
    for k in range(N):
        pts = corners(k, ANGLES[k])
        if k < TIPPED:
            c.polygon(pts, fill="accent!25", color="accent", width=0.8)
        else:
            c.polygon(pts, color="ink", width=0.8)
        c.label((k * STEP + W / 2, 0), str(k), pos="below", size="footnotesize")
    bl, _, _, tl = corners(0, ANGLES[0])
    hit = bl + 0.8 * (tl - bl)           # a point on the left face of domino 0, high up
    c.arrow(hit + np.array([-0.45, 0.0]), hit + np.array([-0.04, 0.0]), color="accent", width=0.8)
    c.text(hit + np.array([-0.45, 0.0]), "push", pos="left", size="footnotesize")
    c.label((N * STEP + 0.05, 0.5), r"\dots", pos="right")
