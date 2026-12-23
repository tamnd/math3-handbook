"""G9, Chapter 3, fig:mint-opening. Crossings in the plane and on the torus.

(a) A circle and the curve r = 1 + 0.34 cos(3 t + 0.4), moved a little. (b) A meridian and a parallel of a torus of
revolution. (c) The torus as the square [-1/2, 1/2]^2 with glued sides, the meridian x = 0 and the bent parallel
(s - 0.3 sin(2 pi s), 0.27 sin(2 pi s)). The program counts 6, 1 and 3 crossings and checks that the bent curve closes
on the torus and does not meet itself.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera
from mhb.figlib.tikz import tint

TAU = 2 * math.pi
T = np.linspace(0, TAU, 241)
ROUND = np.stack([1.02 * np.cos(T) + 0.05, 1.02 * np.sin(T) - 0.03], axis=1)
RAD = 1 + 0.34 * np.cos(3 * T + 0.4)
LOBES = np.stack([RAD * np.cos(T), RAD * np.sin(T)], axis=1)


def crossings(p, q):
    """The common points of two polylines in general position."""
    out = []
    for a, b in zip(p[:-1], p[1:]):
        m = np.stack([np.full(len(q) - 1, b[0] - a[0]), np.full(len(q) - 1, b[1] - a[1])], axis=1)
        e, d = q[1:] - q[:-1], q[:-1] - a
        det = m[:, 0] * e[:, 1] - m[:, 1] * e[:, 0]
        s = (d[:, 0] * e[:, 1] - d[:, 1] * e[:, 0]) / det
        t = (d[:, 0] * m[:, 1] - d[:, 1] * m[:, 0]) / det
        out += [a + x * (b - a) for x in s[(s >= 0) & (s < 1) & (t >= 0) & (t < 1)]]
    return out


SIX = crossings(ROUND, LOBES)
assert len(SIX) == 6

S = np.linspace(-0.5, 0.5, 200)
BENT = np.stack([S - 0.3 * np.sin(TAU * S), 0.27 * np.sin(TAU * S)], axis=1)
MERIDIAN = np.array([(0, -0.5), (0, 0.5)])
THREE = crossings(MERIDIAN, BENT)
assert len(THREE) == 3 and np.allclose(BENT[-1] - BENT[0], (1, 0))
for i in range(0, len(S), 3):
    far = np.abs(S - S[i]) > 0.06
    assert np.linalg.norm(BENT[far] - BENT[i], axis=1).min() > 0.03

BIG, SMALL = 1.0, 0.42
U0, V0 = math.radians(-62), math.radians(48)


def torus(u, v):
    r = BIG + SMALL * np.cos(v)
    return np.stack(np.broadcast_arrays(r * np.cos(u), r * np.sin(u), SMALL * np.sin(v)), axis=-1)


assert np.allclose(torus(U0, V0), torus(np.array([U0]), np.array([V0]))[0])


def seen(p, eye):
    """True if the way from the point p of the torus to the eye does not go through the torus."""
    q = p + np.linspace(0.02, 4, 400)[:, None] * eye
    return ((np.hypot(q[:, 0], q[:, 1]) - BIG) ** 2 + q[:, 2] ** 2 >= SMALL ** 2 - 1e-9).all()


def heads(ax, p, q, n, size=0.05):
    """n arrow heads in the middle of the edge from p to q: edges with equal marks are glued."""
    p, q = np.array(p, float), np.array(q, float)
    d = (q - p) / np.linalg.norm(q - p)
    e = np.array([-d[1], d[0]])
    for k in range(n):
        tip = (p + q) / 2 + (0.6 + k - (n - 1) / 2) * size * d
        ax.polygon([tip, tip - size * d + 0.55 * size * e, tip - size * d - 0.55 * size * e], fill="muted", color="muted",
                   width=0.3)


ALT = ("Three panels. On the left, a circle and a curve with three lobes in the plane cross in six marked points. In the "
       "middle, a torus with one curve round its tube and one curve the long way, which cross in one marked point. On the "
       "right, a square with arrows on opposite sides, a vertical line and a bent curve that crosses it three times.")


@figure("g9-mint-opening", size=(FULL, 1.75), panels=3, share=False, alt=ALT)
def opening(a, b, c):
    a.path(ROUND, color="series1", width=1.4)
    a.path(LOBES, color="series2", width=1.4)
    for p in SIX:
        a.point(p, color="ink", r=2.0)

    b.camera = cam = Camera(-90, 42)
    light = cam.eye + 0.8 * cam.up - 0.5 * cam.right
    light /= np.linalg.norm(light)
    us, vs = np.linspace(0, TAU, 45), np.linspace(0, TAU, 21)
    items = []
    for u0, u1 in zip(us[:-1], us[1:]):
        for v0, v1 in zip(vs[:-1], vs[1:]):
            q = torus(np.array([u0, u1, u1, u0]), np.array([v0, v0, v1, v1]))
            um, vm = (u0 + u1) / 2, (v0 + v1) / 2
            n = np.array([math.cos(vm) * math.cos(um), math.cos(vm) * math.sin(um), math.sin(vm)])
            if n @ cam.eye > -0.15:
                items.append((cam.depth(q.mean(axis=0)), q, tint("muted", 0.88 - 0.33 * max(0.0, float(n @ light)))))
    for _, q, fill in sorted(items, key=lambda it: it[0]):
        b.path(q, color=fill, width=0.2, closed=True, fill=fill)
    for line, colour in ((torus(np.full(121, U0), np.linspace(0, TAU, 121)), "series1"),
                         (torus(np.linspace(0, TAU, 181), np.full(181, V0)), "series2")):
        eyes = [seen(p, cam.eye) for p in line]
        start = 0
        for i in range(1, len(line) + 1):
            if i == len(line) or eyes[i] != eyes[start]:
                part = line[start:min(i + 1, len(line))]
                if len(part) > 1:
                    b.path(part, color=colour, width=1.4 if eyes[start] else 0.7, dash="solid" if eyes[start] else "dashed")
                start = i
    b.point(torus(U0, V0), color="ink", r=2.0)

    h = 0.5
    c.view(-0.6, 0.6, -0.56, 0.56)
    c.polygon([(-h, -h), (h, -h), (h, h), (-h, h)], color="muted", width=0.6)
    for y in (-h, h):
        heads(c, (-h, y), (-0.1, y), 1)
    for x in (-h, h):
        heads(c, (x, -h), (x, 0.2), 2)
    c.path(MERIDIAN, color="series1", width=1.4)
    c.path(BENT, color="series2", width=1.4)
    for p in THREE:
        c.point(p, color="ink", r=2.0)
