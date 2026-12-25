"""G12, Chapter 5, fig:lhaa-lines.

Sixty random lines x1 cos(phi) + x2 sin(phi) = p that meet the unit disk, with phi uniform on [0, pi) and p uniform on
[-1, 1], and an ellipse with the half-axes 0.7 and 0.4. The lines that meet the ellipse are in the accent.

A line meets the ellipse if |p| <= h(phi) = sqrt(0.49 cos^2 + 0.16 sin^2). The program compares the integral of 2h with the
length 3.52 of the ellipse, checks the probability 0.560 with 200000 lines, and counts the lines of the picture.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

U, V, COUNT = 0.7, 0.4, 60


def h(phi):
    return np.sqrt((U * np.cos(phi)) ** 2 + (V * np.sin(phi)) ** 2)


t = (np.arange(4000) + 0.5) * math.pi / 4000
length = 2 * float(np.sum(np.hypot(U * np.sin(t), V * np.cos(t)))) * math.pi / 4000
assert math.isclose(length, 2 * float(np.sum(h(t))) * math.pi / 4000, abs_tol=1e-9)
assert abs(length - 3.52) < 0.005 and abs(length / (2 * math.pi) - 0.560) < 0.0005
rng = np.random.default_rng(1)
PHI, P = rng.uniform(0, math.pi, COUNT), rng.uniform(-1, 1, COUNT)
HIT = np.abs(P) <= h(PHI)
MEET = int(HIT.sum())
assert MEET == 36
many = np.abs(rng.uniform(-1, 1, 200000)) <= h(rng.uniform(0, math.pi, 200000))
assert abs(many.mean() - length / (2 * math.pi)) < 0.005
ALT = ("A circle with an ellipse inside and sixty lines in all directions. The lines that cross the ellipse are "
       "green, the other lines are gray.")


@figure("g12-lhaa-lines", size=(0.6 * FULL, 3.0), alt=ALT)
def picture(c):
    for phi, p, hit in zip(PHI, P, HIT):
        n, d = np.array([math.cos(phi), math.sin(phi)]), np.array([-math.sin(phi), math.cos(phi)])
        s = math.sqrt(1.18 ** 2 - p * p)
        q0, q1 = p * n - s * d, p * n + s * d
        crosses = any(np.hypot(*(p * n + x * d) / [U, V]) <= 1 for x in np.linspace(-1, 1, 4001))
        assert crosses == bool(hit)
        c.path([q0, q1], color="accent" if hit else "muted", width=0.5, layer=1)
    a = np.linspace(0, 2 * math.pi, 145)[:-1]
    c.path(np.stack([U * np.cos(a), V * np.sin(a)], axis=1), closed=True, color="ink", width=1.4, layer=3)
    c.circle((0, 0), 1, color="ink", width=1.0, layer=3)
