"""G9, Chapter 8, fig:cobd-opening. A pair of pants, with five of its slices.

The slice at the height z is the oval of Cassini |w^2 - s| = 1 with w = x + iy, where s = s(z) grows when z falls. For s < 1 it is
one circle, for s = 1 a figure of eight, for s > 1 two circles. So W is the zero set of F = |w^2 - s(z)|^2 - 1. The program checks
that the only point of W where the tangent plane is horizontal is the origin, that the second derivatives there have two signs in the
plane of the slice, and the number of circles of each slice. The outline is the set where the normal is orthogonal to the line of sight.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

TAU = 2 * math.pi
ELEV = 13.0
CAM = Camera(-90, ELEV)
CE, SE = math.cos(math.radians(ELEV)), math.sin(math.radians(ELEV))
TOP, BOTTOM = 1.45, -1.45


def s(z):
    return 1 - 0.55 * z - 0.13 * z * abs(z) / TOP


def ds(z):
    return -0.55 - 0.26 * abs(z) / TOP


def grad(x, y, z):
    a = x * x - y * y - s(z)
    return np.array([4 * x * a + 8 * x * y * y, -4 * y * a + 8 * x * x * y, -2 * a * ds(z)])


def loops(z, n=160):
    """The closed curves of the slice at the height z."""
    c = s(z)
    if c > 1 + 1e-9:
        w = [cmath.sqrt(c + cmath.exp(1j * t)) for t in TAU * np.arange(n) / n]
        return [np.array([(v.real, v.imag, z) for v in w]), np.array([(-v.real, -v.imag, z) for v in w])]
    if c > 1 - 1e-6:
        # The figure of eight: the right loop from the origin to the origin, then the left loop, straight through the crossing.
        w = [cmath.sqrt(1 + cmath.exp(1j * t)) for t in TAU * (np.arange(n) / n - 0.5)]
        w[0] = 0j
        return [np.array([(v.real, v.imag, z) for v in w + [0j] + [-v for v in w[:0:-1]]])]
    out, last = [], None
    for t in 2 * TAU * (np.arange(2 * n) + 0.5) / (2 * n):
        v = cmath.sqrt(c + cmath.exp(1j * t))
        if last is not None and abs(v - last) > abs(v + last):
            v = -v
        out.append((v.real, v.imag, z))
        last = v
    return [np.array(out)]


LEVELS = [TOP, 0.62, 0.0, -0.62, BOTTOM]
assert [len(loops(z)) for z in LEVELS] == [1, 1, 1, 2, 2]
for z in LEVELS:
    for c in loops(z):
        for x, y, h in c[::7]:
            assert np.allclose(abs(complex(x, y) ** 2 - s(h)), 1)
# The slice is singular only where w (w^2 - s) = 0, so on W only at w = 0 with s = 1, the origin.
assert np.allclose(grad(0, 0, 0)[:2], 0) and abs(grad(0, 0, 0)[2]) > 0.5 and np.allclose(s(0), 1)
E = 1e-3
Fxx = (grad(E, 0, 0)[0] - grad(-E, 0, 0)[0]) / (2 * E)
Fyy = (grad(0, E, 0)[1] - grad(0, -E, 0)[1]) / (2 * E)
assert np.allclose([Fxx, Fyy], [-4, 4], atol=1e-3)


def facing(p):
    return -CE * grad(*p)[1] + SE * grad(*p)[2]


def outline(z):
    """The points of a slice where the line of sight touches W, from left to right."""
    out = []
    for c in loops(z, 720):
        v = [facing(p) for p in c]
        for i in range(len(c)):
            a, b = v[i - 1], v[i]
            if a * b < 0:
                out.append(c[i - 1] + a / (a - b) * (c[i] - c[i - 1]))
    return sorted(out, key=lambda p: p[0])


ALT = ("Two panels. On the left, a surface like a pair of trousers: one circle M at the top, two circles of M prime "
       "at the bottom, and the numbers 1 to 5 beside it for five levels: the circle at the top, three levels with "
       "thin horizontal curves, and the two circles at the bottom. On the right, the five slices one below the "
       "other: a circle, a circle with a waist, a figure of eight, two ovals, and two round circles.")


@figure("g9-cobd-opening", size=(FULL, 2.55), panels=2, share=False, ratios=(1.45, 1), alt=ALT)
def opening(a, b):
    a.camera = CAM
    heights = np.linspace(TOP, BOTTOM, 59)
    lid = loops(TOP)[0]
    left = [outline(z)[0] for z in heights]
    right = [outline(z)[-1] for z in heights]
    lo, hi = -0.5, 0.35                          # the height where the outline between the legs begins, by bisection
    assert len(outline(lo)) == 4 and len(outline(hi)) == 2
    for _ in range(24):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if len(outline(mid)) == 4 else (lo, mid)
    inner = [(z, outline(z)) for z in lo + (BOTTOM - lo) * np.linspace(0, 1, 41) ** 2]
    inner = [(q[1], q[2]) for _, q in inner if len(q) == 4]
    legs = [sorted([p for p in c if facing(p) > 0], key=lambda p: p[0]) for c in loops(BOTTOM)]
    legs.sort(key=lambda c: c[0][0])
    back = sorted([p for p in lid if p[1] > 0], key=lambda p: -p[0])
    body = [*left, *legs[0], *[p for p, _ in inner[::-1]], *[q for _, q in inner], *legs[1], *right[::-1], *back]
    a.path(body, color=None, closed=True, fill="series1!16!white")
    a.path(lid, color=None, closed=True, fill="series1!30!white")
    a.path(left, color="series1", width=1.2)
    a.path(right, color="series1", width=1.2)
    a.path([p for p, _ in inner[::-1]] + [q for _, q in inner], color="series1", width=1.2)
    a.path(lid, color="series1", width=1.4, closed=True)
    for i, z in enumerate(LEVELS):
        for c in loops(z, 240):
            see = [facing(p) > 0 for p in c]
            if i == 0:
                continue
            for want, dash, width in ((True, "solid", 1.4 if i == 4 else 0.7), (False, "dashed", 0.5)):
                if not want and i < 4:
                    continue
                k = next(j for j in range(len(c)) if see[j] == want and see[j - 1] != want)
                run, runs = [], []
                for j in range(k, k + len(c)):
                    j %= len(c)
                    if see[j] == want:
                        run.append(c[j])
                    elif run:
                        runs.append(run)
                        run = []
                runs += [run] if run else []
                for r in runs:
                    if len(r) > 1:
                        a.path(r[::2] + [r[-1]], color="series1" if i == 4 else "ink", width=width, dash=dash)
        a.label((2.0, 0, z), str(i + 1), pos="center", color="ink")
    a.label((-1.55, 0, TOP), "M", pos="center", color="series1")
    a.label((-2.05, 0, BOTTOM), "M'", pos="center", color="series1")
    a.label((0.0, -1.0, 0.98), "W", pos="center", color="series1")
    for i, z in enumerate(LEVELS):
        y = -1.95 * i
        for c in loops(z, 90):
            b.path([(p[0], p[1] + y) for p in c], color="series1", width=1.2, closed=True)
        b.label((-2.35, y), str(i + 1), pos="center", color="ink")
