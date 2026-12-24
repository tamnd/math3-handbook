"""N20, Chapter 7, fig:isop-steiner. An L-shaped polygon after one, two and six Steiner symmetrizations in random directions.

The angles are pi x / (2^31 - 1) with x -> 48271 x mod 2^31 - 1 and the start 1, as in the Go package of the chapter. The first number is not used. The program
symmetrizes a polygon in vertical strips, checks that the area is 5 each time and that the perimeter falls, and compares the
perimeters with the table of the chapter. The pictures are turned back, so that all of them have the same axes.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

M = 2 ** 31 - 1


def area(p):
    q = np.roll(p, -1, axis=0)
    return (p[:, 0] * q[:, 1] - q[:, 0] * p[:, 1]).sum() / 2


def center(p):
    q = np.roll(p, -1, axis=0)
    c = p[:, 0] * q[:, 1] - q[:, 0] * p[:, 1]
    return ((p + q) * c[:, None]).sum(axis=0) / (6 * area(p))


def perimeter(p):
    return np.linalg.norm(p - np.roll(p, -1, axis=0), axis=1).sum()


def turn(p, t):
    c, s = math.cos(t), math.sin(t)
    return p @ np.array([[c, s], [-s, c]])


def steiner(p):
    xs = np.unique(np.round(p[:, 0], 12))
    low, high = [], []
    for u, v in zip(xs, xs[1:]):
        left = right = 0.0
        for a, b in zip(p, np.roll(p, -1, axis=0)):
            sign = -0.5
            if a[0] > b[0]:
                a, b, sign = b, a, 0.5
            if a[0] < (u + v) / 2 < b[0]:
                m = (b[1] - a[1]) / (b[0] - a[0])
                left += sign * (a[1] + m * (u - a[0]))
                right += sign * (a[1] + m * (v - a[0]))
        low += [(u, -left), (v, -right)]
        high += [(u, left), (v, right)]
    out = []
    for q in low + high[::-1]:
        if not out or math.dist(q, out[-1]) > 1e-10:
            out.append(q)
    if math.dist(out[0], out[-1]) < 1e-10:
        out.pop()
    return np.array(out)


P = np.array([(0, 0), (3, 0), (3, 1), (1, 1), (1, 3), (0, 3)], dtype=float)
P -= center(P)
SHOW, seed, total, last = {0: (P, None)}, 48271, 0.0, perimeter(P)
for k in range(1, 7):
    seed = seed * 48271 % M
    t = math.pi * seed / M
    P = steiner(turn(P, t))
    total += t
    assert abs(area(P) - 5) < 1e-9 and perimeter(P) < last
    last = perimeter(P)
    assert np.abs(center(P)).max() < 1e-9
    SHOW[k] = turn(P, -total), total
PER = {k: perimeter(SHOW[k][0]) for k in (0, 1, 2, 6)}
print("perimeters", PER)
assert [round(PER[k], 3) for k in (0, 1, 2, 6)] == [12, 11.184, 9.585, 8.091]
ALT = ("Four pictures of the same area. The first is an L-shaped polygon. The second and the third are irregular polygons that are "
       "symmetric to a dashed line. The fourth, after six steps, is nearly round. Under them are the perimeters.")


@figure("n20-isop-steiner", size=(FULL * 0.95, 1.7), panels=4, share=True, alt=ALT)
def draw(*axes):
    for a, k in zip(axes, (0, 1, 2, 6)):
        p, t = SHOW[k]
        a.path(p, closed=True, color="accent", width=1.0, fill=tint("accent", 0.8), layer=1)
        if t is not None:
            d = 2.1 * np.array([math.cos(t), -math.sin(t)])
            a.segment(-d, d, color="ink", width=0.7, dash="dashed")
        a.caption = f"{PER[k]:.3f}"
