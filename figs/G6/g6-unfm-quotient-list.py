"""G6, Chapter 9, fig:unfm-quotient-list. The Riemann surfaces covered by the sphere, the plane and the disc.

Three rows in one panel. The left column has the simply connected surface, and an arrow leads to the surfaces that it covers.
Planes are drawn as parallelograms with hollow dots for the missing points. The outline of the genus 2 surface is the boundary
of the union of two ellipses with the half axes 0.72 and 0.42 whose centres are 1.14 apart. The program checks that the two
ellipses meet, that no drawing leaves its column, and the Euler characteristics 2 - 2g of the compact surfaces.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

AX, BX, STEP = 0.72, 0.42, 1.14
assert STEP < 2 * AX
assert [2 - 2 * g for g in (0, 1, 2)] == [2, 0, -2]
ROWS = [0.0, -1.75, -3.5]
COLS = [0.0, 2.45, 4.75, 7.3]
HALF = 0.78
assert COLS[1] - COLS[0] > 2 * HALF + 0.6 and COLS[2] - COLS[1] > 2 * HALF
assert COLS[3] - COLS[2] > HALF + AX + STEP / 2


def outline(g):
    cs = [STEP * (k - (g - 1) / 2) for k in range(g)]
    pts = []
    for cx in cs:
        for t in np.linspace(0, 2 * math.pi, 361)[:-1]:
            p = (cx + AX * math.cos(t), BX * math.sin(t))
            if all(((p[0] - o) / AX) ** 2 + (p[1] / BX) ** 2 >= 1 - 1e-9 for o in cs if o != cx):
                pts.append(p)
    top = sorted([p for p in pts if p[1] > 0], key=lambda p: -p[0])
    return top + sorted([p for p in pts if p[1] <= 0], key=lambda p: p[0])


def compact(c, o, g):
    q = [(o[0] + x, o[1] + y) for x, y in outline(g)]
    c.region(q, color="accent", k=0.86)
    c.path(q, color="ink", width=0.8, closed=True)
    for k in range(g):
        cx = o[0] + STEP * (k - (g - 1) / 2)
        for w, y, h, s, e in ((0.33, 0.055, 0.135, 200, 340), (0.26, -0.06, 0.095, 28, 152)):
            t = np.radians(np.linspace(s, e, 50))
            c.path(np.stack([cx + w * np.cos(t), o[1] + y + h * np.sin(t)], axis=1), color="ink", width=0.8)


def plane(c, o, missing=()):
    q = [(o[0] + x, o[1] + y) for x, y in ((-HALF, -0.36), (0.5, -0.36), (HALF, 0.36), (-0.5, 0.36))]
    c.region(q, color="accent", k=0.86)
    c.path(q, color="ink", width=0.5, closed=True)
    for x in missing:
        c.point((o[0] + x, o[1]), hollow=True, r=1.9)


ALT = ("Three rows. Top: a sphere, marked P 1. Middle: a plane, marked C, an arrow, then a plane with one missing point, marked C "
       "without 0, and a torus, marked C over Lambda. Bottom: a disc, marked D, an arrow, then a ring, marked r less than absolute "
       "value of z less than R, a plane with two missing points, marked C without 0 and 1, and a surface with two holes, marked g = 2.")


@figure("g6-unfm-quotient-list", size=(FULL, 3.2), alt=ALT)
def plot(c):
    o = (COLS[0], ROWS[0])
    c.circle(o, 0.5, color="ink", width=0.8)
    c.region([(o[0] + 0.5 * math.cos(t), o[1] + 0.5 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)], color="accent",
             k=0.86)
    for a0, a1, dash in ((180, 360, "solid"), (0, 180, "dashed")):
        t = np.radians(np.linspace(a0, a1, 60))
        c.path(np.stack([o[0] + 0.5 * np.cos(t), o[1] + 0.14 * np.sin(t)], axis=1), color="muted", width=0.5, dash=dash)
    plane(c, (COLS[0], ROWS[1]))
    plane(c, (COLS[1], ROWS[1]), (0.0,))
    compact(c, (COLS[2], ROWS[1]), 1)
    o = (COLS[0], ROWS[2])
    ring = np.linspace(0, 2 * math.pi, 145)
    c.region([(o[0] + 0.5 * math.cos(t), o[1] + 0.5 * math.sin(t)) for t in ring], color="accent", k=0.86)
    c.circle(o, 0.5, color="ink", width=0.8, dash="dashed")
    o = (COLS[1], ROWS[2])
    c.region([(o[0] + 0.5 * math.cos(t), o[1] + 0.5 * math.sin(t)) for t in ring]
             + [(o[0] + 0.22 * math.cos(t), o[1] + 0.22 * math.sin(t)) for t in ring[::-1]], color="accent", k=0.86)
    c.circle(o, 0.5, color="ink", width=0.8, dash="dashed")
    c.circle(o, 0.22, color="ink", width=0.8, dash="dashed")
    plane(c, (COLS[2], ROWS[2]), (-0.18, 0.18))
    compact(c, (COLS[3], ROWS[2]), 2)
    for y in ROWS[1:]:
        c.arrow((COLS[0] + HALF + 0.15, y), (COLS[1] - HALF - 0.15, y), color="ink", width=0.8)
    names = {(0, 0): r"\mathbb{P}^1", (0, 1): r"\mathbb{C}", (1, 1): r"\mathbb{C} \setminus \{0\}",
             (2, 1): r"\mathbb{C}/\Lambda", (0, 2): r"\mathbb{D}", (1, 2): "r < |z| < R",
             (2, 2): r"\mathbb{C} \setminus \{0, 1\}", (3, 2): "g = 2"}
    for (i, j), s in names.items():
        c.label((COLS[i], ROWS[j] - 0.55), s, pos="below", size="footnotesize")
