"""F11, Chapter 9, fig:hfib-coverings. The three classes of three-sheeted coverings of the circle.

Three panels, one for each conjugacy class of permutations of {0, 1, 2}: the identity, the transposition (0 1) and
the cycle (0 1 2). Each panel has the circle S^1 as an ellipse at the bottom, with base on its right side, and the
total space above it. The point of the total space over the angle theta of the circle is drawn at the point of the
ellipse at theta, raised by a height. Over base the three points 0, 1, 2 lie on a dashed vertical line, at the
heights LEVEL[0] > LEVEL[1] > LEVEL[2].

Each closed curve of a total space starts at a point i over base and goes once around for each point of the orbit
of i. The program builds the curves from the permutation: the height is the level of i at theta = 0, the level of
sigma(i) at theta = 2 pi, and so on, joined on each trip by a smooth step that is flat over base. It checks
that each curve is closed, that after k trips it is over base at the level of sigma^k(i), and that the curves
together pass over base exactly at the three marked points.
"""

import math

import numpy as np

from mhb.figlib import figure

W, H = 5.3, 2.3
RX, RY = 0.62, 0.14
YC = 0.45                              # the height of the base circles
LEVEL = [1.95, 1.6, 1.25]              # the heights of the points 0, 1, 2 over base
CENTERS = [0.85, 2.65, 4.45]
PERMS = [(0, 1, 2), (1, 0, 2), (1, 2, 0)]      # sigma as the list sigma(0), sigma(1), sigma(2)
NAMES = [r"\mathrm{id}", r"(0\ 1)", r"(0\ 1\ 2)"]


def orbits(s):
    seen, out = set(), []
    for i in range(3):
        if i not in seen:
            o, j = [], i
            while j not in o:
                o.append(j)
                j = s[j]
            seen.update(o)
            out.append(o)
    return out


def height(orbit, th):
    """The level of orbit[k] at th = 2 pi k, and on the trip k it moves to the level of orbit[k + 1] by the smooth
    step (1 - cos(pi u)) / 2 in the fraction u of the trip, so that it is flat over base."""
    n = len(orbit)
    k = min(int(th // (2 * math.pi)), n - 1)
    u = th / (2 * math.pi) - k
    a, b = LEVEL[orbit[k]], LEVEL[orbit[(k + 1) % n]]
    return a + (b - a) * (1 - math.cos(math.pi * u)) / 2


def curve(cx, orbit):
    n = len(orbit)
    ths = np.linspace(0, 2 * math.pi * n, 160 * n + 1)
    return np.array([[cx + RX * math.cos(t), RY * math.sin(t) + height(orbit, t)] for t in ths])


CURVES = []
for cx, s in zip(CENTERS, PERMS):
    cs = []
    hits = []
    for o in orbits(s):
        pts = curve(cx, o)
        assert np.allclose(pts[0], pts[-1])                                   # closed
        for k in range(len(o)):
            q = pts[160 * k]
            assert abs(q[0] - (cx + RX)) < 1e-12 and abs(q[1] - LEVEL[o[k]]) < 1e-12
            assert o[(k + 1) % len(o)] == s[o[k]]                              # the next point is sigma of it
            hits.append(o[k])
        cs.append((o, pts))
    assert sorted(hits) == [0, 1, 2]
    CURVES.append(cs)

ALT = ("Three panels side by side, each with a flat ellipse at the bottom for the circle and a point base on its "
       "right. Above base a dashed line meets the total space at three points, 0 at the top, 1 and 2 below. Left, "
       "for the identity: three separate rings. Middle, for (0 1): one curve that goes twice around through 0 "
       "and 1, and one ring through 2. Right, for (0 1 2): one curve that goes three times around through 0, 1 "
       "and 2. Small arrows show the direction of travel.")


@figure("f11-hfib-coverings", size=(W, H), alt=ALT)
def coverings(c):
    c.view(0, W, 0, H)
    th = np.linspace(0, 2 * math.pi, 241)
    for p, (cx, cs, name) in enumerate(zip(CENTERS, CURVES, NAMES)):
        c.path(np.stack([cx + RX * np.cos(th), YC + RY * np.sin(th)], axis=1), color="ink", width=0.9, closed=True)
        base = np.array([cx + RX, YC])
        c.path([base, (cx + RX, LEVEL[0] + 0.2)], color="muted", width=0.4, dash="dashed")
        for o, pts in cs:
            n = len(o)
            c.curve(pts, width=1.1)
            for k in range(n):                      # an arrow on the front of each trip
                i = 160 * k + 120
                c.arrow(pts[i - 6], pts[i], color="accent", width=1.1)
        for i in range(3):
            q = (cx + RX, LEVEL[i])
            c.point(q, r=1.8)
            c.label(q, str(i), pos="right", size="footnotesize")
        c.point(base, r=1.8)
        if p == 0:
            c.label(base, r"\mathrm{base}", pos="below right", size="footnotesize")
            c.label((cx - RX - 0.03, YC), "S^1", pos="left", size="footnotesize")
        c.label((cx, 0.08), name, pos="center", size="footnotesize")
