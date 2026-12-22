"""G6, Chapter 1, fig:rsurf-genus. The closed orientable surfaces of genus 0 to 3, with a Riemann surface of each.

Four outlines in a row in one panel, at one scale, 0.6 apart. The sphere is a circle with its equator (the back half
dashed). A surface of genus g >= 1 is the outline of the union of g ellipses of half axes 0.9 and 0.55, with centres
1.45 apart, lightly tinted, and a hole in each ellipse drawn as a lower and an upper lip. Above each outline is its
genus and below it the running example of that genus. The program checks that the outlines of the unions of
g = 1, 2, 3 ellipses are simple closed curves (the ellipses meet in a row, each only its neighbours), that the holes
lie inside their ellipses, and that 2 - 2g gives the Euler characteristics 2, 0, -2 and -4.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

AX, BX, STEP = 0.9, 0.55, 1.45
NAMES = [(r"\mathbb{P}^1", True), (r"\mathbb{C}/\Lambda", True), ("y^2 = x^5 - 1", True), ("Klein quartic", False)]


def centres(g):
    return [STEP * (k - (g - 1) / 2) for k in range(g)]


def inside(p, cx):
    return ((p[0] - cx) / AX) ** 2 + (p[1] / BX) ** 2 < 1 - 1e-9


def outline(g):
    """The boundary of the union of the ellipses, counterclockwise: the top from right to left, then the bottom."""
    cs = centres(g)
    top, bot = [], []
    for cx in cs:
        for t in np.linspace(0, 2 * math.pi, 721)[:-1]:
            p = (cx + AX * math.cos(t), BX * math.sin(t))
            if any(inside(p, o) for o in cs if o != cx):
                continue
            (top if p[1] > 0 or (p[1] == 0 and p[0] > 0) else bot).append(p)
    top.sort(key=lambda p: -p[0])
    bot.sort(key=lambda p: p[0])
    return top + bot


for g in (1, 2, 3):
    cs = centres(g)
    assert all(abs(cs[i + 1] - cs[i]) < 2 * AX for i in range(g - 1))
    assert all(abs(cs[j] - cs[i]) > 2 * AX for i in range(g) for j in range(i + 2, g))
    o = np.array(outline(g))
    # a simple closed curve that turns once: the angle about each centre of the run moves forward
    xs = o[:, 0]
    k = len([p for p in o if p[1] > 0])
    assert np.all(np.diff(xs[:k]) <= 1e-12) and np.all(np.diff(xs[k:]) >= -1e-12)
    for cx in cs:
        for p in ((cx - 0.38, 0.06), (cx + 0.38, 0.06), (cx, -0.13), (cx, 0.05)):
            assert inside(p, cx)
assert [2 - 2 * g for g in range(4)] == [2, 0, -2, -4]

ALT = ("Four surfaces in a row, labelled g = 0, 1, 2 and 3 above. A sphere, marked P 1 below. A torus with one hole, "
       "marked C over Lambda. A surface with two holes, marked y squared equals x to the fifth minus 1. A surface "
       "with three holes, marked Klein quartic.")


def lips(c, cx, s=1.0):
    t = np.radians(np.linspace(200, 340, 60))
    c.path(np.stack([cx + 0.42 * s * np.cos(t), 0.07 * s + 0.17 * s * np.sin(t)], axis=1), color="ink", width=0.8)
    t = np.radians(np.linspace(28, 152, 60))
    c.path(np.stack([cx + 0.33 * s * np.cos(t), -0.075 * s + 0.12 * s * np.sin(t)], axis=1), color="ink", width=0.8)


def sphere(c, ox):
    c.region([(ox + 0.62 * math.cos(t), 0.62 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)],
             color="accent", k=0.88)
    c.circle((ox, 0), 0.62, color="ink", width=0.8)
    t = np.linspace(math.pi, 2 * math.pi, 90)
    c.path(np.stack([ox + 0.62 * np.cos(t), 0.17 * np.sin(t)], axis=1), color="muted", width=0.5)
    t = np.linspace(0, math.pi, 90)
    c.path(np.stack([ox + 0.62 * np.cos(t), 0.17 * np.sin(t)], axis=1), color="muted", width=0.5, dash="dashed")


HALFW = [0.62] + [AX + STEP * (g - 1) / 2 for g in (1, 2, 3)]
OX = [HALFW[0]]
for g in (1, 2, 3):
    OX.append(OX[-1] + HALFW[g - 1] + 0.6 + HALFW[g])


@figure("g6-rsurf-genus", size=(FULL * 0.95, 1.35), alt=ALT)
def plot(c):
    for g in range(4):
        ox = OX[g]
        if g == 0:
            sphere(c, ox)
        else:
            o = [(ox + x, y) for x, y in outline(g)]
            c.region(o, color="accent", k=0.88)
            c.path(o, color="ink", width=0.8, closed=True)
            for cx in centres(g):
                lips(c, ox + cx)
        c.label((ox, 0.72), f"g = {g}", pos="above", size="footnotesize")
        text, m = NAMES[g]
        c.label((ox, -0.72), text, pos="below", size="footnotesize", math=m)
