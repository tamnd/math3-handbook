"""G17, Chapter 4, fig:hypg-axes.

The motions u = t_0 and v = t_4 of the octagon group, their axes, and the pale lines of the tiling. The two shaded discs
are bounded by geodesics that meet the axis of u at a right angle at the points q and u(q).

The program computes the ends of the axes as fixed points and checks that u maps the outside of the first disc onto the
second one.
"""

import cmath
import math

import numpy as np

from mhb.figlib import WIDE, figure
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
ALL = [np.eye(2, dtype=complex)]


def known(m):
    a = np.array(ALL)
    return bool(np.any(np.abs(a[:, 0, 1] / a[:, 1, 1] - m[0, 1] / m[1, 1]) < 1e-7))


layer = list(ALL)
for _ in range(3):
    new = []
    for m in layer:
        for g in GENS:
            if not known(m @ g):
                new.append(m @ g)
                ALL.append(m @ g)
    layer = new
assert len(ALL) == 1 + 8 + 56 + 392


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


def ends(m):
    # the two fixed points, first the one from which m moves away
    c, d, b = m[1, 0], m[1, 1] - m[0, 0], -m[0, 1]
    s = cmath.sqrt(d * d - 4 * c * b)
    p = [(-d + s) / (2 * c), (-d - s) / (2 * c)]
    return sorted(p, key=lambda z: abs(act(m, 0.9 * z) - z), reverse=True)


def shift(z, v):
    return (v + z) / (1 + z.conjugate() * v)


def dist(z, w):
    return 2 * math.atanh(abs((w - z) / (1 - z.conjugate() * w)))


def axis(m):
    # the point of the axis that is nearest to 0, and the direction of the axis there
    p, q = ends(m)
    assert abs(abs(p) - 1) < 1e-9 and abs(abs(q) - 1) < 1e-9
    half = (p + q) / 2
    foot = half / (1 + math.sqrt(1 - abs(half) ** 2)) if abs(half) > 1e-12 else 0j
    u = (q - foot) / (1 - foot.conjugate() * q)
    assert abs(shift(foot, -u) - p) < 1e-9
    return lambda s: shift(foot, math.tanh(s / 2) * u), lambda s, t: shift(shift(foot, math.tanh(s / 2) * u), 1j * u * t)


def turn(f, s):
    # the direction of the axis at the point at s
    z = f(s)
    e = (f(s + 1e-6) - z) / (1 - z.conjugate() * f(s + 1e-6))
    return z, e / abs(e)


U, V = GENS[0], GENS[4]
FU, FV = axis(U)[0], axis(V)[0]
four = ends(U) + ends(V)
assert min(abs(four[i] - four[j]) for i in range(4) for j in range(i)) > 0.1
STEP = 2 * math.acosh(abs((U[0, 0] + U[1, 1]).real) / 2)
for f, m in ((FU, U), (FV, V)):
    assert all(abs(act(m, f(s)) - f(s + STEP)) < 1e-9 for s in (-3.0, -1.0, 0.0, 0.7))


def wall(f, s):
    # the geodesic at a right angle to the axis at s, from one end to the other
    z, e = turn(f, s)
    return [shift(z, 1j * e * math.tanh(t / 2)) for t in np.linspace(-16, 16, 161)]


def cap(f, s, sign):
    # the disc behind this geodesic, up to the edge of the model
    w = wall(f, s)
    a, b = w[-1], w[0]
    far = f(sign * 40.0)
    t0, t1 = cmath.phase(a / far), cmath.phase(b / far)
    return w + [far * cmath.exp(1j * (t0 + (t1 - t0) * i / 60)) for i in range(61)]


FIRST, SECOND = wall(FU, -STEP / 2), wall(FU, STEP / 2)
for z in FIRST[40:121]:
    w = act(U, z)
    assert min(abs(w - q) for q in SECOND) < 0.02
assert abs(act(U, FU(-STEP / 2)) - FU(STEP / 2)) < 1e-9
ALT = ("A disc with the pale lines of a tiling by octagons. Two coloured arcs run from edge to edge of the disc and do "
       "not meet; arrows on them show the directions of the motions u and v. At both ends of the arc of u a shaded part "
       "of the disc is cut off by an arc at a right angle.")


@figure("g17-hypg-axes", size=(WIDE, 2.9), alt=ALT)
def axes(a):
    a.view(-1.04, 1.04, -1.04, 1.04)
    for s, sign in ((-STEP / 2, -1), (STEP / 2, 1)):
        a.path(xy(cap(FU, s, sign)), color=None, closed=True, fill=tint("accent", 0.75))
    for m in ALL:
        a.path(outline(m), color="muted", width=0.25, closed=True)
    a.circle((0, 0), 1.0, color="muted", width=0.6)
    for w in (FIRST, SECOND):
        a.path(xy(w), color="ink", width=0.9)
    for f, name in ((FU, "u"), (FV, "v")):
        a.path(xy([f(s) for s in np.linspace(-16, 16, 161)]), color="accent", width=1.6)
        a.path(xy([f(s) for s in np.linspace(-STEP / 2, STEP / 2, 41)]), color="accent", width=1.6, arrow="->")
        for s in (-1.5, -0.5, 0.5, 1.5):
            p = f(s * STEP)
            a.point((p.real, p.imag), r=1.6)
        for z in (f(-40.0), f(40.0)):
            a.point((z.real, z.imag), color="accent", r=1.9)
        p = f(0.0)
        out = math.degrees(cmath.phase(-p)) if abs(p) > 1e-9 else 90
        a.label((p.real, p.imag), name, pos=out, color="accent")
