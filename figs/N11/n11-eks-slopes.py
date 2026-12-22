"""N11, Chapter 10, fig:eks-slopes. The upper contact set of u = (1 - |x|^2)(1 + 2.2 x_1^2) on the unit disk, and its slopes.

The program finds the contact set by a direct test against a grid of the disk, and the set of slopes p for which the
largest value of u - p x is inside the disk. It checks that the area of the slopes is the integral of |det D^2 u| over
the contact set, and that the slopes fill the disk of radius M/d.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

K = 2.2


def u(x, y):
    return (1 - x * x - y * y) * (1 + K * x * x)


def grad(x, y):
    s = 1 - x * x - y * y
    return -2 * x * (1 + K * x * x) + 2 * K * x * s, -2 * y * (1 + K * x * x)


def det(x, y):
    s, w = 1 - x * x - y * y, 1 + K * x * x
    xx, yy, xy = -2 * w - 8 * K * x * x + 2 * K * s, -2 * w, -4 * K * x * y
    return xx * yy - xy * xy


R = np.linspace(0, 1, 161)
T = np.linspace(0, 2 * math.pi, 361)[:-1]
X, Y = np.outer(R, np.cos(T)).ravel(), np.outer(R, np.sin(T)).ravel()
U = u(X, Y)


def contact(x, y):
    p, q = grad(x, y)
    return bool(np.all(U <= u(x, y) + p * (X - x) + q * (Y - y) + 1e-9))


def cut(good, a, b):
    """The end of the good part between a (good) and b (bad)."""
    for _ in range(18):
        m = (a + b) / 2
        a, b = (m, b) if good(m) else (a, m)
    return a


# The half x > 0 of the contact set: on each line x_2 = y an interval of x_1.
TOP = math.sqrt((K - 1) / (2 * K))
YS, LEFT, RIGHT = [], [], []
H = 0.02
for j in range(-49, 50):
    y = H * j
    edge = math.sqrt(1 - y * y)
    seeds = [x for x in np.linspace(0.01, edge - 1e-4, 60) if contact(x, y)]
    if seeds:
        YS.append(y)
        LEFT.append(cut(lambda x: contact(x, y), seeds[0], max(0.0, seeds[0] - edge / 50)))
        RIGHT.append(cut(lambda x: contact(x, y), seeds[-1], edge))
# The gap is the ellipse 2 K x_1^2 + K x_2^2 < K - 1. On its edge u is largest over the line x_2 = y.
SEMI = math.sqrt((K - 1) / K)
assert all(abs(a - math.sqrt(max(0.0, K - 1 - K * y * y) / (2 * K))) < (2.5e-2 if abs(y) < 0.72 else 0.06)
           for y, a in zip(YS, LEFT))
assert all(math.sqrt(1 - y * y) - b < 1e-2 for y, b in zip(YS, RIGHT))
MASS = 0.0
for y, a, b in zip(YS, LEFT, RIGHT):
    xs = np.linspace(a, b, 101)
    v = np.abs(det(xs, y))
    MASS += 2 * H * float((v[:-1] + v[1:]).sum() / 2 * (b - a) / 100)

INSIDE = X * X + Y * Y < 1 - 1e-9


def inner(p, q):
    k = int(np.argmax(U - p * X - q * Y))
    return bool(INSIDE[k])


ANG = [2 * math.pi * k / 180 for k in range(180)]
RAD = [cut(lambda r: inner(r * math.cos(a), r * math.sin(a)), 0.1, 9.0) for a in ANG]
AREA = sum(r * r for r in RAD) / 2 * 2 * math.pi / 180
assert abs(AREA - MASS) < 0.03 * AREA, (AREA, MASS)
M = u(TOP, 0)
assert min(RAD) > M / 2

ALT = ("(a) A disk with two shaded regions, one on the left and one on the right, and a white ellipse between them. "
       "(b) One shaded region in the plane of slopes, cut by a vertical line into two halves, with a small circle about "
       "the origin inside it.")


@figure("n11-eks-slopes", size=(FULL * 0.9, 2.3), panels=2, share=False, aspect="equal", alt=ALT)
def draw(one, two):
    arc = [math.pi * k / 120 - math.pi / 2 for k in range(121)]
    half = [(math.cos(t), math.sin(t)) for t in arc] + [(TOP * math.cos(t), SEMI * math.sin(t)) for t in arc[::-1]]
    one.path(half, color=None, closed=True, fill=tint("accent", 0.55), layer=0)
    one.path([(-x, y) for x, y in half], color=None, closed=True, fill=tint("ink", 0.75), layer=0)
    for y in (SEMI, -SEMI):
        one.segment((0, y), (0, math.copysign(1, y)), color="white", width=0.8)
    one.circle((0, 0), 1, color="ink", width=1.0)
    one.points([(TOP, 0), (-TOP, 0)], color="ink")
    one.label((0, 1), "u = 0", pos="above", size="footnotesize")
    rim = [(r * math.cos(a), r * math.sin(a)) for r, a in zip(RAD, ANG)]
    up, down = rim[45], rim[135]
    # grad u maps the right half (x_1 > TOP) to negative first slopes
    two.path([q for q in rim if q[0] >= 0] and rim[135:] + rim[:46], color=None, closed=True, fill=tint("ink", 0.75), layer=0)
    two.path(rim[45:136], color=None, closed=True, fill=tint("accent", 0.55), layer=0)
    two.path(rim, color="ink", width=0.8, closed=True)
    two.segment(up, down, color="white", width=0.8)
    two.circle((0, 0), M / 2, color="ink", width=1.2)
    two.point((0, 0), color="ink", r=1.4)
    two.label((M / 2 * 0.72, -M / 2 * 0.72), r"B_{M/d}", pos="below right", size="footnotesize")
