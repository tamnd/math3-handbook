"""G5, Chapter 4, fig:covr-sphere-rp2. The sphere over the projective plane: antipodal pairs, two caps and a half circle.

The sphere is the unit sphere in space, drawn by an orthographic projection from azimuth -60 degrees and elevation
30 degrees; parts behind the sphere are dashed. (a) Three points x_1, x_2, x_3 on the front half, with their antipodes
-x_i on the back half, each pair joined by a dashed segment through the centre. The cap V is the set of the points at
an angle less than 25 degrees from the north pole, and -V is its image under y -> -y. (b) The half circle
m(s) = (sin pi s cos phi, sin pi s sin phi, cos pi s), s in [0, 1], on the meridian of the longitude phi = -5
degrees, from the north pole x to the south pole -x. The program checks that the caps are
disjoint, that each x_i is in front and -x_i behind, that no x_i lies in a cap, and that m starts at x, ends at -x and
lies on the sphere, in front up to s = 0.7; the end near -x is behind and dashed.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

AZ, EL = math.radians(-60), math.radians(30)
E = np.array([math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL)])
A = np.array([-math.sin(AZ), math.cos(AZ), 0.0])
B = np.cross(E, A)
CAP = math.radians(25)


def sph(lat, lon):
    la, lo = math.radians(lat), math.radians(lon)
    return np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])


def screen(q):
    return np.array([q @ A, q @ B])


def front(q):
    return q @ E >= 0


def m(s):
    phi = AZ + math.radians(55)
    return np.array([math.sin(math.pi * s) * math.cos(phi), math.sin(math.pi * s) * math.sin(phi), math.cos(math.pi * s)])


NORTH = np.array([0.0, 0.0, 1.0])
PAIRS = [sph(35, -20), sph(-30, -100), sph(15, -140)]
for x in PAIRS:
    assert front(x) and not front(-x)
    for pole in (NORTH, -NORTH):
        assert math.acos(np.clip(x @ pole, -1, 1)) > CAP + 0.1
assert 2 * CAP < math.pi                       # V and -V are disjoint
RIM = [np.array([math.sin(CAP) * math.cos(t), math.sin(CAP) * math.sin(t), math.cos(CAP)])
       for t in np.linspace(0, 2 * math.pi, 145)]
assert all(front(q) for q in RIM)
S = np.linspace(0, 1, 121)
assert np.allclose(m(0), NORTH) and np.allclose(m(1), -NORTH)
assert all(abs(np.linalg.norm(m(s)) - 1) < 1e-12 for s in S)
assert all(front(m(s)) for s in S if s <= 0.7) and not front(m(1))

ALT = ("Two pictures of a sphere. In the first, three pairs of opposite points, each pair joined by a dashed segment "
       "through the centre, and a shaded cap V at the top with a fainter shaded cap -V at the bottom, behind. In the "
       "second, a thick half circle runs from the north pole x down the front of the sphere to the south pole -x; "
       "its last part, near -x, lies behind and is dashed.")


def ball(c):
    c.circle((0, 0), 1, color="ink", width=0.8)
    eq = [np.array([math.cos(t), math.sin(t), 0.0]) for t in np.linspace(0, 2 * math.pi, 241)]
    fr = [screen(q) for q in eq if front(q)]
    bk = [q for q in eq if not front(q)]
    i = next(k for k in range(len(eq)) if not front(eq[k]))
    order = eq[i:] + eq[:i]
    back = [screen(q) for q in order if not front(q)]
    frontpts = [screen(q) for q in order if front(q)]
    c.path(frontpts, color="muted", width=0.6)
    c.path(back, color="muted", width=0.5, dash="dashed")
    assert len(fr) + len(bk) == len(eq)


@figure("g5-covr-sphere-rp2", size=(FULL * 0.75, 2.0), panels=2, alt=ALT)
def plot(a, b):
    ball(a)
    a.region([screen(q) for q in RIM], color="accent", k=0.6, edge="accent", width=0.8)
    a.region([screen(-q) for q in RIM], color="accent", k=0.85)
    a.path([screen(-q) for q in RIM], color="accent", width=0.6, dash="dashed", closed=True)
    a.label(screen(NORTH) + np.array([0, -0.1]), "V", pos="center", size="footnotesize", color="accent")
    a.label(screen(-NORTH) + np.array([0, 0.1]), "-V", pos="center", size="footnotesize", color="accent")
    for i, x in enumerate(PAIRS):
        a.segment(screen(x), screen(-x), color="ink", width=0.5, dash="dashed")
        a.point(screen(x), r=1.6)
        a.point(screen(-x), r=1.6, hollow=True)
    a.label(screen(PAIRS[0]), "x_1", pos="right", size="footnotesize")
    a.label(screen(-PAIRS[0]), "-x_1", pos="left", size="footnotesize")
    a.label((0.95, 0.95), "S^2", pos="center", size="footnotesize")
    ball(b)
    b.path([screen(m(s)) for s in S if front(m(s))], color="accent", width=1.6)
    b.path([screen(m(s)) for s in S if not front(m(s))], color="accent", width=1.0, dash="dashed")
    b.point(screen(NORTH), "x", pos="left", r=1.6)
    b.point(screen(-NORTH), "-x", pos="left", r=1.6, hollow=True)
