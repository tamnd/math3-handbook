"""G6, Chapter 3, fig:sdf-residues. A surface of genus 2 minus three discs round the poles of a differential.

The surface is the outline of the union of two ellipses of half axes 0.9 and 0.55 with centres 1.45 apart, with two
holes, as in g6-rsurf-genus. Three small discs round p_1, p_2 and p_3 are white, and the rest M is shaded. The arrows on
the circles run clockwise, so that M is on the left. The program checks that the discs lie on the front of the surface,
away from the holes and from each other, and that the left normal of each arrow points away from the disc, into M.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

AX, BX, STEP, RD = 0.9, 0.55, 1.45, 0.155
CENTRES = (-STEP / 2, STEP / 2)
POLES = [(-1.36, 0.02), (0.0, -0.02), (1.02, 0.31)]


def inside(p, cx, s=1.0):
    return ((p[0] - cx) / AX) ** 2 + (p[1] / BX) ** 2 < s


def outline():
    top, bot = [], []
    for cx in CENTRES:
        for t in np.linspace(0, 2 * math.pi, 721)[:-1]:
            p = (cx + AX * math.cos(t), BX * math.sin(t))
            if any(inside(p, o, 1 - 1e-9) for o in CENTRES if o != cx):
                continue
            (top if p[1] > 0 or (p[1] == 0 and p[0] > 0) else bot).append(p)
    return sorted(top, key=lambda p: -p[0]) + sorted(bot, key=lambda p: p[0])


for i, p in enumerate(POLES):
    ring = [(p[0] + RD * math.cos(t), p[1] + RD * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 90)]
    assert all(any(inside(q, cx) for cx in CENTRES) for q in ring)
    assert all(((q[0] - cx) / 0.42) ** 2 + (q[1] / 0.12) ** 2 > 1 for q in ring for cx in CENTRES)
    assert all(math.dist(p, o) > 2 * RD for o in POLES[i + 1:])
    t = 0.9
    tangent = np.array([math.sin(t), -math.cos(t)])         # clockwise
    left = np.array([-tangent[1], tangent[0]])
    assert left @ np.array([math.cos(t), math.sin(t)]) > 0.99

ALT = ("A shaded surface with two holes. Three white discs are cut out of it, one near its left end, one in the "
       "middle and one at the upper right, with the points p 1, p 2 and p 3 inside them. An arrow on the circle "
       "round each disc runs clockwise. The shaded rest is marked M.")


def lips(c, cx):
    t = np.radians(np.linspace(200, 340, 60))
    c.path(np.stack([cx + 0.42 * np.cos(t), 0.07 + 0.17 * np.sin(t)], axis=1), color="ink", width=0.8)
    t = np.radians(np.linspace(28, 152, 60))
    c.path(np.stack([cx + 0.33 * np.cos(t), -0.075 + 0.12 * np.sin(t)], axis=1), color="ink", width=0.8)


@figure("g6-sdf-residues", size=(FULL * 0.75, 1.75), alt=ALT)
def plot(c):
    o = outline()
    c.region(o, color="accent", k=0.72)
    c.path(o, color="ink", width=0.9, closed=True)
    for cx in CENTRES:
        lips(c, cx)
    for k, p in enumerate(POLES):
        c.circle(p, RD, color="ink", width=1.0, fill="white")
        for t in (0.9, 0.9 + math.pi):
            c.arrow((p[0] + RD * math.cos(t + 0.2), p[1] + RD * math.sin(t + 0.2)),
                    (p[0] + RD * math.cos(t - 0.1), p[1] + RD * math.sin(t - 0.1)), width=1.0)
        c.point((p[0], p[1] + 0.055), r=1.4)
        c.label((p[0], p[1] + 0.055), f"p_{k + 1}", pos="below", size="footnotesize", gap=1.5)
    c.label((-0.72, -0.31), "M", pos="center", size="small")
