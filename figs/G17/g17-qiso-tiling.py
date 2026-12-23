"""G17, Chapter 2, fig:qiso-tiling.

Left: the octagon P of fig:qiso-octagon and its images gamma P for all gamma of length at most 3 in the generators t_0,
..., t_7: 1 + 8 + 56 + 392 = 457 octagons. Right: the centres gamma 0 for the length at most 2, and a hyperbolic segment
between the centres of two octagons with a common side.

The program finds the elements by a search and compares the matrices up to the sign, so equal elements count once.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

N = 8
RIN = math.acosh(1 / math.tan(math.pi / N))
ROUT = math.acosh(1 / math.tan(math.pi / N) ** 2)
CORNERS = [math.tanh(ROUT / 2) * cmath.exp(2j * math.pi * (k - 0.5) / N) for k in range(N + 1)]


def rotate(t):
    return np.array([[cmath.exp(0.5j * t), 0], [0, cmath.exp(-0.5j * t)]])


def push(d):
    return np.array([[math.cosh(d / 2), math.sinh(d / 2)], [math.sinh(d / 2), math.cosh(d / 2)]], dtype=complex)


def act(m, z):
    return (m[0, 0] * z + m[0, 1]) / (m[1, 0] * z + m[1, 1])


def partner(k):
    return k + 2 if k % 4 in (0, 1) else k - 2


def geodesic(z, w, n):
    u = (w - z) / (1 - z.conjugate() * w)
    s = [math.tanh(math.atanh(abs(u)) * i / n) * u / abs(u) for i in range(n + 1)]
    return [(v + z) / (1 + z.conjugate() * v) for v in s]


GENS = [rotate(2 * math.pi * k / N) @ push(2 * RIN) @ rotate(math.pi - 2 * math.pi * partner(k) / N) for k in range(N)]
SPHERES = [[np.eye(2, dtype=complex)]]
ALL = [SPHERES[0][0]]


def known(m):
    # the centre tells the octagon, and the action is free
    a = np.array(ALL)
    return bool(np.any(np.abs(a[:, 0, 1] / a[:, 1, 1] - m[0, 1] / m[1, 1]) < 1e-7))


for _ in range(3):
    new = []
    for m in SPHERES[-1]:
        for g in GENS:
            if not known(m @ g):
                new.append(m @ g)
                ALL.append(m @ g)
    SPHERES.append(new)
assert [len(s) for s in SPHERES] == [1, 8, 56, 392]
ALT = ("Two discs. On the left an octagon in the middle has 8 octagons at its sides, and more and smaller ones follow up "
       "to the edge of the disc, in three lighter and lighter shades. On the right the centre of the disc is joined to 8 "
       "points, and each of these to 7 more, in front of the pale lines of the octagons.")


def xy(pts):
    return [(z.real, z.imag) for z in pts]


def outline(m):
    pts = []
    for k in range(N):
        z, w = act(m, CORNERS[k]), act(m, CORNERS[k + 1])
        size = abs(z - w)
        n = 16 if size > 0.3 else 8 if size > 0.1 else 3 if size > 0.03 else 1
        pts += geodesic(z, w, n)[:-1]
    return xy(pts)


@figure("g17-qiso-tiling", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def tiling(a, b):
    for panel in (a, b):
        panel.view(-1.02, 1.02, -1.02, 1.02)
        panel.circle((0, 0), 1.0, color="muted", width=0.6)
    for n, (k, width) in enumerate(((0.55, 0.8), (0.32, 0.6), (0.16, 0.45), (0.06, 0.25))):
        for m in SPHERES[n]:
            a.path(outline(m), color="ink", width=width, closed=True, fill=tint("accent", k))
    for n in range(3):
        for m in SPHERES[n]:
            b.path(outline(m), color="light", width=0.4, closed=True)
    small = [m for s in SPHERES[:3] for m in s]
    centre = [m[0, 1] / m[1, 1] for m in small]
    edges = 0
    for i, m in enumerate(small):
        for g in GENS:
            h = m @ g
            for j in range(i + 1, len(small)):
                if abs(centre[j] - h[0, 1] / h[1, 1]) < 1e-7:
                    b.path(xy(geodesic(centre[i], centre[j], 8)), color="accent", width=1.0)
                    edges += 1
    assert edges == 64
    b.scatter(xy(centre), color="ink", r=1.3)
    b.point((0, 0), r=2.2)
