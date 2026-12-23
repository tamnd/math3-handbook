"""G12, Chapter 12, fig:mahl-modular.

The modular domain F and its images under words in tau -> tau + 1 and tau -> -1/tau, with the gluing of its boundary.

The program computes the images with integer matrices, checks that random points come into F by the reduction, that no
two images have a common interior point among the random points, and that the area of F is pi/3.
"""

import math
import random

from mhb.figlib import FULL, figure, tint

RHO = complex(0.5, math.sqrt(3) / 2)


def act(g, t):
    p, q, r, s = g
    return (p * t + q) / (r * t + s)


def mul(g, h):
    return (g[0] * h[0] + g[1] * h[2], g[0] * h[1] + g[1] * h[3], g[2] * h[0] + g[3] * h[2], g[2] * h[1] + g[3] * h[3])


def norm(g):
    return max(g, tuple(-x for x in g))


def in_f(t, e=0.0):
    return abs(t) >= 1 - e and abs(t.real) <= 0.5 + e


WORDS = {norm((1, 0, 0, 1))}
NEW = set(WORDS)
for _ in range(9):
    NEW = {norm(mul(g, h)) for g in NEW for h in ((1, 1, 0, 1), (1, -1, 0, 1), (0, -1, 1, 0))} - WORDS
    WORDS |= NEW
R = random.Random(3)
for _ in range(400):
    z = complex(R.uniform(-1, 1), R.uniform(0.35, 2))
    hits = [g for g in WORDS if in_f(act((g[3], -g[1], -g[2], g[0]), z))]
    assert len(hits) == 1
N = 20000
assert abs(sum(1 / math.sqrt(1 - ((i + 0.5) / N - 0.5) ** 2) for i in range(N)) / N - math.pi / 3) < 1e-8
TOP = 2.35
ALT = ("The upper half-plane. A dark region between the lines x = -1/2 and x = 1/2 and above the unit circle. Around it are "
       "lighter copies, bounded by circles, which become smaller toward the real axis.")
ARC = [complex(math.cos(a), math.sin(a)) for a in [math.pi / 3 + i * math.pi / 3 / 40 for i in range(41)]]
SIDE = [complex(0.5, RHO.imag * math.exp(i / 40 * 6.0)) for i in range(41)]
DOMAIN = SIDE[::-1] + ARC + [-z.conjugate() for z in SIDE]


@figure("g12-mahl-modular", size=(0.94 * FULL, 3.0), alt=ALT)
def picture(c):
    X = 1.5
    for g in sorted(WORDS):
        if g[2] == 0:
            n = g[1] * g[3]
            if abs(n) > 1:
                continue
            pts = [(n + z.real, z.imag) for z in ARC]
            pts = [(n + 0.5, TOP)] + pts + [(n - 0.5, TOP)]
        else:
            pts = [act(g, z) for z in DOMAIN]
            if max(abs(z.real) for z in pts) > X + 1e-9 or max(z.imag for z in pts) < 0.09:
                continue
            pts = [(z.real, z.imag) for z in pts]
        main = g == (1, 0, 0, 1)
        odd = (g[0] * g[3] + g[1] + g[2]) % 2
        c.polygon(pts, fill=tint("accent", 0.55 if main else (0.9 if odd else 0.97)), color="ink" if main else "muted",
                  width=0.0 if main else 0.5, layer=2 if main else 1)
    for s in (-1, 1):
        c.path([(s / 2, RHO.imag), (s / 2, TOP)], color="ink", width=1.4, layer=3)
        c.arrow((s / 2, 1.5), (s / 2, 1.75), color="ink", width=1.4, layer=4)
        a, b = math.radians(90 - s * 19), math.radians(90 - s * 12)
        c.arrow((math.cos(a), math.sin(a)), (math.cos(b), math.sin(b)), color="ink", width=1.4, layer=4)
    c.path([(z.real, z.imag) for z in ARC], color="ink", width=1.4, layer=3)
    c.path([(-X - 0.15, 0), (X + 0.15, 0)], color="ink", width=0.7, layer=4)
    for x, t in ((-1, "-1"), (0, "0"), (1, "1")):
        c.label((x, 0), t, pos="below", gap=4)
    c.point((0, 1), color="ink", r=2.0)
    c.label((0, 1), "i", pos="above", gap=4)
    c.label((0, 1.75), r"\mathcal{F}", pos="center")
    c.point((0.5, RHO.imag), color="ink", r=2.0)
    c.point((-0.5, RHO.imag), color="ink", r=2.0)
