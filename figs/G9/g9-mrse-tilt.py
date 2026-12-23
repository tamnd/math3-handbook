"""G9, Chapter 6, fig:mrse-tilt. Level curves of the height r sin u cos(al) + (R + r cos u) cos v sin(al) on the torus.

(a) al = 0. (b) sin(al) = 0.15, with r/R = 0.4. On a level c the value of cos v is a function of u, so each level curve is
computed from a formula. The program checks the four critical points, their values and the signs of the second derivatives.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R, r, SIN = 1.0, 0.4, 0.15
AL, COS = math.asin(SIN), math.sqrt(1 - SIN ** 2)
PI = math.pi


def h(u, v):
    return r * np.sin(u) * COS + (R + r * np.cos(u)) * np.cos(v) * SIN


POINTS = [(PI / 2 - AL, 0.0, 2), (-PI / 2 - AL, 0.0, 1), (PI / 2 + AL, PI, 1), (-PI / 2 + AL, PI, 0)]
for (u, v, k), want in zip(POINTS, (R * SIN + r, R * SIN - r, -R * SIN + r, -R * SIN - r)):
    e = 1e-4
    assert abs(h(u, v) - want) < 1e-12
    assert abs(h(u + e, v) - h(u - e, v)) < 1e-9 and abs(h(u, v + e) - h(u, v - e)) < 1e-9
    huu, hvv = (h(u + e, v) + h(u - e, v) - 2 * want) / e ** 2, (h(u, v + e) + h(u, v - e) - 2 * want) / e ** 2
    huv = h(u + e, v + e) - h(u + e, v - e) - h(u - e, v + e) + h(u - e, v - e)
    assert abs(huv) / e ** 2 < 1e-3 and int(huu < 0) + int(hvv < 0) == k


def cosv(u, c):
    return (c - r * np.sin(u) * COS) / ((R + r * np.cos(u)) * SIN)


def curves(c, n=1441):
    """The level c in the window: arcs v = arccos and v = -arccos over the intervals of u where |cos v| <= 1."""
    u = np.linspace(-PI, PI, n)
    ok = abs(cosv(u, c)) <= 1
    out, i = [], 0

    def end(good, bad):
        for _ in range(50):
            m = (good + bad) / 2
            good, bad = (m, bad) if abs(cosv(m, c)) <= 1 else (good, m)
        return good

    while i < n:
        if not ok[i]:
            i += 1
            continue
        j = i
        while j + 1 < n and ok[j + 1]:
            j += 1
        a = end(u[i], u[i - 1]) if i else u[0]
        b = end(u[j], u[j + 1]) if j + 1 < n else u[-1]
        s = (a + b) / 2 - (b - a) / 2 * np.cos(np.linspace(0, PI, 61))
        v = np.arccos(np.clip(cosv(s, c), -1, 1))
        assert np.allclose(h(s, v), c, atol=1e-9)
        out += [np.stack([s, w], axis=-1) for w in (v, -v, 2 * PI - v)]
        i = j + 1
    return out


LYING = [r * math.sin(k * PI / 12) for k in range(-5, 6)]
OTHER = [-0.5, -0.42, -0.33, -0.17, -0.06, 0.06, 0.17, 0.33, 0.42, 0.5]
ALT = ("Two squares with level curves, the coordinates of a torus. On the left all level curves are vertical lines, and two "
       "of them, drawn thick, consist of critical points. On the right two of the level curves are figures with a crossing. "
       "There are four marked critical points with the indices 2, 1, 1 and 0. The points of index 2 and 0 are inside small "
       "closed curves, and the points of index 1 are at the crossings.")


@figure("g9-mrse-tilt", size=(FULL * 0.88, 2.45), panels=2, alt=ALT)
def tilt(a, b):
    box = [(-PI, -PI / 2), (PI, -PI / 2), (PI, 3 * PI / 2), (-PI, 3 * PI / 2)]
    for ax in (a, b):
        ax.view(-PI - 0.75, PI + 0.3, -PI / 2 - 0.75, 3 * PI / 2 + 0.3)
        ax.polygon(box, color="muted", width=0.6)
        for x, t in ((-PI / 2, r"-\frac{\pi}{2}"), (PI / 2, r"\frac{\pi}{2}")):
            ax.label((x, -PI / 2), t, pos="below", gap=3, color="muted", size="footnotesize")
        for y, t in ((0, "0"), (PI, r"\pi")):
            ax.label((-PI, y), t, pos="left", gap=3, color="muted", size="footnotesize")
        ax.label((0, -PI / 2), "u", pos="below", gap=4)
        ax.label((-PI, PI / 2), "v", pos="left", gap=4)
    for c in LYING:
        for x in (math.asin(c / r), PI - math.asin(c / r)):
            x = (x + PI) % (2 * PI) - PI
            a.segment((x, -PI / 2), (x, 3 * PI / 2), color="series1", width=0.6)
    for x in (-PI / 2, PI / 2):
        a.segment((x, -PI / 2), (x, 3 * PI / 2), color="series2", width=2.0)

    def cut(p):
        """The part of an arc in the window -pi/2 <= v <= 3 pi/2."""
        k = (p[:, 1] >= -PI / 2 - 1e-9) & (p[:, 1] <= 3 * PI / 2 + 1e-9)
        idx = np.flatnonzero(k)
        for g in np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1):
            if len(g) > 1:
                yield p[max(g[0] - 1, 0):g[-1] + 2]

    for c in OTHER + [R * SIN - r, -R * SIN + r]:
        crit = abs(abs(c) - (r - R * SIN)) < 1e-12
        for p in curves(c):
            for q in cut(p):
                q = np.stack([q[:, 0], np.clip(q[:, 1], -PI / 2, 3 * PI / 2)], axis=-1)
                b.path(q, color="ink" if crit else "series1", width=1.0 if crit else 0.6)
    for u, v, k in POINTS:
        b.point((u, v), color="series2", r=2.2)
        b.label((u, v), str(k), pos="right" if k == 1 else "below", gap=3, color="series2")
