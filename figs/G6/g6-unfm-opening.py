"""G6, Chapter 9, fig:unfm-opening. The sphere, the plane and the disc with some geodesics.

(a) The unit sphere seen by an orthogonal projection, with four great circles, the parts behind the sphere dashed. (b) A square
piece of the plane with four lines. (c) The unit disc with its hyperbolic metric and four geodesics: in each panel three
geodesics pass through one point a and the fourth does not. The program checks that the great circles through a lie on the
sphere and in planes through its centre, that every two great circles meet, that the fourth line of (b) is parallel to the
first, and that the curves of (c) lie on circles orthogonal to the unit circle or on lines through 0.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

# (a) the view direction is E, the picture has the axes RIGHT and UP
E = np.array([math.cos(0.4), 0.0, math.sin(0.4)])
RIGHT = np.array([0.0, 1.0, 0.0])
UP = np.cross(E, RIGHT)
assert abs(np.linalg.norm(UP) - 1) < 1e-12
PA = 0.25 * RIGHT + 0.35 * UP
PA = PA + math.sqrt(1 - PA @ PA) * E


def great(n, k=241):
    """The great circle in the plane with the normal n."""
    n = n / np.linalg.norm(n)
    u = np.cross(n, [0.3, 0.5, 0.8])
    u = u / np.linalg.norm(u)
    v = np.cross(n, u)
    return np.array([math.cos(t) * u + math.sin(t) * v for t in np.linspace(0, 2 * math.pi, k)])


T1 = np.cross(PA, UP)
T1 = T1 / np.linalg.norm(T1)
T2 = np.cross(PA, T1)
NORMALS = [math.cos(t) * T1 + math.sin(t) * T2 for t in (0.1, 1.15, 2.2)] + [0.25 * RIGHT + 0.9 * UP + 0.3 * E]
GREAT = [great(n) for n in NORMALS]
for n, q in zip(NORMALS[:3], GREAT[:3]):
    assert abs(n @ PA) < 1e-12 and np.allclose(np.linalg.norm(q, axis=1), 1) and np.allclose(q @ n, 0)
for i in range(4):
    for j in range(i):
        assert np.linalg.norm(np.cross(NORMALS[i], NORMALS[j])) > 0.1

# (b) lines through B0 and one parallel to the first of them
B0 = np.array([0.25, 0.3])
DIRS = [np.array([math.cos(t), math.sin(t)]) for t in (0.15, 1.2, 2.25)]
B1 = np.array([-0.1, -0.5])

# (c)
A = 0.25 + 0.3j
PHI = cmath.phase(A)


def through(a, t):
    u = cmath.exp(1j * t)
    return [(r * u + a) / (1 + a.conjugate() * r * u) for r in np.linspace(-1, 1, 121)]


HYP = [through(A, t) for t in (0.15, 1.2, 2.25)] + [through(-0.35 - 0.52j, 2.35)]
for q in HYP:
    p, m, r = q[0], q[60], q[-1]
    M = 2 * np.array([[(m - p).real, (m - p).imag], [(r - p).real, (r - p).imag]])
    c = complex(*np.linalg.solve(M, [abs(m) ** 2 - abs(p) ** 2, abs(r) ** 2 - abs(p) ** 2]))
    assert abs(abs(c) ** 2 - 1 - abs(p - c) ** 2) < 1e-9
assert min(abs(z - w) for z in HYP[3] for q in HYP[:3] for w in q[1:-1]) > 0.02

ALT = ("Three panels. (a) A sphere with four great circles. Three of them pass through a marked point in front. (b) A square piece of "
       "the plane with four straight lines. Three pass through a marked point, and the fourth is parallel to one of them. (c) The unit "
       "disc with four circular arcs that meet the unit circle at right angles. Three pass through a marked point, and the fourth "
       "meets none of them.")


def xy(z):
    return (z.real, z.imag)


@figure("g6-unfm-opening", size=(FULL, 1.95), panels=3, alt=ALT)
def plot(a, b, c):
    a.region([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)], color="muted", k=0.88)
    a.circle((0, 0), 1, color="ink", width=1.0)
    for i, q in enumerate(GREAT):
        front = q @ E >= 0
        k = int(np.argmax(front & ~np.roll(front, 1)))
        q, front = np.roll(q[:-1], -k, axis=0), None
        front = q @ E >= -1e-9
        m = int(np.argmin(front)) if not front.all() else len(q)
        p = np.stack([q @ RIGHT, q @ UP], axis=1)
        col = "series1" if i < 3 else "series2"
        a.path(p[:m], color=col, width=0.9)
        a.path(np.concatenate([p[m - 1:], p[:1]]), color=col, width=0.45, dash="dashed")
    a.point((PA @ RIGHT, PA @ UP), r=1.7)
    s = 0.95
    b.view(-1, 1, -1, 1)
    b.region([(-s, -s), (s, -s), (s, s), (-s, s)], color="muted", k=0.88)
    for i, (p, d) in enumerate([(B0, d) for d in DIRS] + [(B1, DIRS[0])]):
        ts = sorted([(e * s - p[j]) / d[j] for j in (0, 1) for e in (-1, 1)])
        b.segment(p + ts[1] * d, p + ts[2] * d, color="series1" if i < 3 else "series2", width=0.9)
    b.point(B0, r=1.7)
    c.region([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)], color="muted", k=0.88)
    c.circle((0, 0), 1, color="ink", width=1.0)
    for i, q in enumerate(HYP):
        c.path([xy(z) for z in q], color="series1" if i < 3 else "series2", width=0.9)
    c.point(xy(A), r=1.7)
