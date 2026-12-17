"""G2, Chapter 12, fig:erl-opening. One triangle under a Euclidean motion, an affine map and a projective map.

The triangle T has the corners A = (0, 0), B = (1.4, 0) and C = (0.4, 1), and M is the midpoint of AB. The three maps
are the rotation by 25 degrees followed by a translation, the affine map u -> N u + t with N = ((1, 0.6), (0, 0.8)),
and the projective map u -> (u1 / (1 - 0.3 u1) + 1.8, u2 / (1 - 0.3 u1)). The program checks that the motion keeps the
side lengths, that the affine map keeps midpoints and maps the line through the midpoints of AC and BC to a line
parallel to the image of AB, and that the projective map keeps lines but moves the image of M off the midpoint of the
image of AB by more than 0.3.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = [np.array(p, float) for p in ((0, 0), (1.4, 0), (0.4, 1.0))]


def mid(p, q):
    return (p + q) / 2


def motion(u):
    a = math.radians(25)
    return np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]) @ u + np.array([2.0, -0.15])


def affine(u):
    return np.array([[1.0, 0.6], [0.0, 0.8]]) @ u + np.array([1.9, 0.0])


def proj(u):
    w = 1 - 0.3 * u[0]
    return np.array([u[0] / w + 1.8, u[1] / w])


def cross(p, q):
    return p[0] * q[1] - p[1] * q[0]


MAPS = (motion, affine, proj)
M = mid(T[0], T[1])
for i in range(3):
    j = (i + 1) % 3
    assert abs(np.linalg.norm(motion(T[i]) - motion(T[j])) - np.linalg.norm(T[i] - T[j])) < 1e-12
    assert np.allclose(affine(mid(T[i], T[j])), mid(affine(T[i]), affine(T[j])))
    # a projective map keeps lines: the image of the midpoint of a side lies on the image of the side
    p, q, m = proj(T[i]), proj(T[j]), proj(mid(T[i], T[j]))
    assert abs(cross(q - p, m - p)) < 1e-12
assert abs(cross(affine(mid(T[0], T[2])) - affine(mid(T[1], T[2])), affine(T[1]) - affine(T[0]))) < 1e-12
assert np.linalg.norm(proj(M) - mid(proj(T[0]), proj(T[1]))) > 0.3

ALT = ("Three panels, each with the shaded triangle T and its image, with the midpoint of the lower side marked. "
       "Left: the image is the same triangle, turned. Middle: the image is a slanted triangle, and the midpoint goes "
       "to the midpoint. Right: the image is a stretched triangle; the image of the midpoint lies on the lower side "
       "but left of its middle, which is marked by a hollow dot.")


@figure("g2-erl-opening", size=(FULL, 1.4), panels=3, alt=ALT)
def opening(*cs):
    for c, f in zip(cs, MAPS):
        c.region(T)
        c.polygon(T, color="muted", width=0.8)
        c.point(M, r=1.4)
        c.label(mid(T[0], T[2]), "T", pos="left")
        img = [f(p) for p in T]
        c.polygon(img, color="accent", width=1.1)
        c.point(f(M), r=1.4)
    cs[2].point(mid(proj(T[0]), proj(T[1])), hollow=True, r=1.6)
