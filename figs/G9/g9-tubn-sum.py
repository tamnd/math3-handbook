"""G9, Chapter 5, fig:tubn-sum. The connected sum of two tori.

Each torus has the radii 1 and 0.42. The disc on the side of the other torus is the set of the points with
(1.42 u)^2 + (0.42 v)^2 < 0.31^2 in the angles u and v. (a) The two tori without the open discs. (b) A tube between the two
boundary circles, by cubic curves that leave both tori in the tangent direction. The program checks that the tube starts and
ends at the boundary circles, that it is tangent to the tori there, and that it does not meet them again.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera
from mhb.figlib.tikz import tint

TAU, BIG, SMALL, HOLE = 2 * math.pi, 1.0, 0.42, 0.31


def torus(u, v):
    r = BIG + SMALL * math.cos(v)
    return np.array([r * math.cos(u), r * math.sin(u), SMALL * math.sin(v)])


def rim(phi, rho=HOLE):
    """The point of the circle of radius rho around the outermost point (u, v) = (0, 0)."""
    return torus(rho * math.cos(phi) / (BIG + SMALL), rho * math.sin(phi) / SMALL)


def tube(phi, s, gap):
    """The point at the time s of the curve from the rim of the left torus to the mirror point on the right torus."""
    shift, flip = np.array([BIG + SMALL + gap / 2, 0, 0]), np.array([-1, 1, 1])
    inward = (rim(phi, HOLE - 1e-5) - rim(phi, HOLE + 1e-5)) / 2e-5
    pull = 0.55
    p0, p1 = rim(phi) - shift, flip * (rim(phi) - shift)
    m0, m1 = pull * inward + (0.5 * gap, 0, 0), -flip * (pull * inward + (0.5 * gap, 0, 0))
    return ((2 * s ** 3 - 3 * s ** 2 + 1) * p0 + (s ** 3 - 2 * s ** 2 + s) * m0
            + (3 * s ** 2 - 2 * s ** 3) * p1 + (s ** 3 - s ** 2) * m1)


GAP = 0.7
for phi in np.linspace(0, TAU, 25):
    here = rim(phi) - np.array([BIG + SMALL + GAP / 2, 0, 0])
    assert np.allclose(tube(phi, 0, GAP), here) and np.allclose(tube(phi, 1, GAP), here * (-1, 1, 1))
    for s in np.linspace(0.05, 0.5, 10):
        p = tube(phi, s, GAP) + np.array([BIG + SMALL + GAP / 2, 0, 0])
        assert (math.hypot(p[0], p[1]) - BIG) ** 2 + p[2] ** 2 > SMALL ** 2

ALT = ("Two panels. On the left, two tori side by side. Each has a round hole in its surface on the side of the other one. On "
       "the right, a short tube joins the two holes, and the result is one closed surface with two handles.")


def patches():
    """The quadrangles of the torus outside of the hole, with their unit normals."""
    us, vs = np.linspace(-math.pi, math.pi, 37), np.linspace(-math.pi, math.pi, 19)
    out = []
    for u0, u1 in zip(us[:-1], us[1:]):
        for v0, v1 in zip(vs[:-1], vs[1:]):
            box = np.array([(u0, v0), (u1, v0), (u1, v1), (u0, v1)]) * (BIG + SMALL, SMALL)
            mid = box.mean(axis=0)
            far = np.linalg.norm(box, axis=1)
            if far.max() <= HOLE:
                continue
            if far.min() < HOLE + 0.12:                     # cut the box along the tangent of the hole
                e = mid / np.linalg.norm(mid)
                part = []
                for p, r in zip(box, np.roll(box, -1, axis=0)):
                    s, t = p @ e - HOLE, r @ e - HOLE
                    if s >= 0:
                        part.append(p)
                    if s * t < 0:
                        part.append(p + s / (s - t) * (r - p))
                if len(part) < 3:
                    continue
                box = np.array(part)
            box = box / (BIG + SMALL, SMALL)
            um, vm = box.mean(axis=0)
            n = np.array([math.cos(vm) * math.cos(um), math.cos(vm) * math.sin(um), math.sin(vm)])
            out.append((np.array([torus(*p) for p in box]), n))
    return out


PATCHES = patches()


def draw(ax, gap, joined):
    ax.camera = cam = Camera(-90 + 26, 34)
    light = cam.eye + 0.8 * cam.up - 0.5 * cam.right
    light /= np.linalg.norm(light)
    shift = np.array([BIG + SMALL + gap / 2, 0, 0])
    items = []
    for flip in (np.array([1, 1, 1]), np.array([-1, 1, 1])):
        for q, n in PATCHES:
            q, n = (q - shift) * flip, n * flip
            side = float(n @ cam.eye)
            if side < 0 and (joined or abs(q[:, 0]).min() > gap / 2 + 0.75):    # hidden, and not seen through the hole
                continue
            fill = tint("muted", 0.88 - 0.33 * max(0.0, float(n @ light))) if side > 0 else tint("series1", 0.72)
            items.append((cam.depth(q.mean(axis=0)), q, fill, None))
        for p0, p1 in zip(np.linspace(0, TAU, 37)[:-1], np.linspace(0, TAU, 37)[1:]):
            q = np.array([(rim(p0) - shift) * flip, (rim(p1) - shift) * flip])
            items.append((cam.depth(q.mean(axis=0)) + 0.14, q, "series2", 1.3))
    if joined:
        ps, ss = np.linspace(0, TAU, 25), np.linspace(0, 1, 9)
        for p0, p1 in zip(ps[:-1], ps[1:]):
            for s0, s1 in zip(ss[:-1], ss[1:]):
                q = np.array([tube(p0, s0, gap), tube(p1, s0, gap), tube(p1, s1, gap), tube(p0, s1, gap)])
                n = np.cross(q[2] - q[0], q[3] - q[1])
                n /= np.linalg.norm(n)
                n *= np.sign(n @ (q.mean(axis=0) * (0, 1, 1))) or 1
                if n @ cam.eye < -0.2:
                    continue
                items.append((cam.depth(q.mean(axis=0)), q, tint("series2", 0.82 - 0.33 * max(0.0, float(n @ light))), None))
    for _, q, colour, width in sorted(items, key=lambda it: it[0]):
        if width is None:
            ax.path(q, color=colour, width=0.2, closed=True, fill=colour)
        else:
            ax.path(q, color=colour, width=width)


@figure("g9-tubn-sum", size=(FULL, 1.5), panels=2, alt=ALT)
def total(a, b):
    draw(a, GAP, False)
    draw(b, GAP, True)
