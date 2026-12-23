"""G9, Chapter 6, fig:mrse-affine. The squared distance on the curve z1 z2 = 1 in C^2.

With z1 = e^(s + i th) the distance function of p = (0.8, 0.3) is L = A(s) - B(s) cos th with A = e^(2s) + e^(-2s) + 0.73 and
B = 1.6 e^s + 0.6 e^(-s). So a level is given by cos th = (A - c)/B. The critical points have sin th = 0. The program checks
that there is one minimum on the line th = 0 and one minimum on the line th = pi, a saddle point of L.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

PI, S = math.pi, 1.05


def big_a(s):
    return np.exp(2 * s) + np.exp(-2 * s) + 0.73


def big_b(s):
    return 1.6 * np.exp(s) + 0.6 * np.exp(-s)


def dist(th, s):
    return big_a(s) - big_b(s) * np.cos(th)


for th, s in ((0.3, 0.2), (2.0, -0.7)):
    z = cmath.exp(complex(s, th))
    assert abs(abs(z - 0.8) ** 2 + abs(1 / z - 0.3) ** 2 - dist(th, s)) < 1e-12

g = np.linspace(-3, 3, 60001)
CRIT = []
for th in (0.0, PI):
    v = dist(th, g)
    k = np.flatnonzero((v[1:-1] < v[:-2]) & (v[1:-1] < v[2:])) + 1
    assert len(k) == 1 and len(np.flatnonzero((v[1:-1] > v[:-2]) & (v[1:-1] > v[2:]))) == 0
    CRIT.append((float(g[k[0]]), float(v[k[0]])))
(S0, L0), (S1, L1) = CRIT
assert L0 < L1 and np.all(big_b(g) > 0)      # so L grows from th = 0 to th = pi for each s


def cos_th(s, c):
    return (big_a(s) - c) / big_b(s)


def curves(c, n=2001):
    """The level c for 0 <= th <= pi, over the intervals of s where |cos th| <= 1."""
    s = np.linspace(-S, S, n)
    ok = abs(cos_th(s, c)) <= 1 + 1e-12

    def end(good, bad):
        for _ in range(50):
            m = (good + bad) / 2
            good, bad = (m, bad) if abs(cos_th(m, c)) <= 1 else (good, m)
        return good

    idx, out = np.flatnonzero(ok), []
    for q in np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1):
        a = end(s[q[0]], s[q[0] - 1]) if q[0] else s[0]
        b = end(s[q[-1]], s[q[-1] + 1]) if q[-1] + 1 < n else s[-1]
        t = (a + b) / 2 - (b - a) / 2 * np.cos(np.linspace(0, PI, 81))
        out.append(np.stack([np.arccos(np.clip(cos_th(t, c), -1, 1)), t], axis=-1))
    return out


LEVELS = [0.7, 1.2, 1.9, 2.8, 3.8, 5.6, 6.6]
assert L0 < min(LEVELS) and max(c for c in LEVELS if c < 5) < L1 < 5.6
Q = 1.9                                      # the scale of s in panel (a)
V = 0.42                                     # the scale of the values in panel (b)
ALT = ("Two panels. On the left, a rectangle with the coordinates theta and s and level curves. Closed curves surround a "
       "marked minimum on the line theta equals 0. The level curve through the saddle point meets both sides of the rectangle "
       "in the marked saddle point, which is one point of the cylinder. On the right, two graphs over s. Both have one "
       "minimum. The graph for theta equals pi lies above the graph for theta equals 0.")


@figure("g9-mrse-affine", size=(FULL * 0.95, 2.3), panels=2, share=False, ratios=(1.25, 1.0), alt=ALT)
def affine(a, b):
    a.view(-PI - 0.75, PI + 0.55, -Q * S - 0.75, Q * S + 0.15)
    a.polygon([(-PI, -Q * S), (PI, -Q * S), (PI, Q * S), (-PI, Q * S)], color="muted", width=0.6)
    for c in LEVELS + [L1]:
        for p in curves(c):
            for s in (-1, 1):
                a.path(p * (s, Q), color="ink" if c == L1 else "series1", width=1.0 if c == L1 else 0.7)
    a.point((0, Q * S0), color="series2", r=2.2)
    a.label((0, Q * S0), "0", pos="below", gap=3, color="series2")
    for s, pos in ((-1, "left"), (1, "right")):
        a.point((s * PI, Q * S1), color="series2", r=2.2)
        a.label((s * PI, Q * S1), "1", pos=pos, gap=4, color="series2")
    for x, t in ((-PI, r"-\pi"), (0, "0"), (PI, r"\pi")):
        a.label((x, -Q * S), t, pos="below", gap=3, color="muted", size="footnotesize")
    a.label((PI / 2, -Q * S), r"\theta", pos="below", gap=3)
    for y in (-1, 1):
        a.label((-PI, Q * y), str(y), pos="left", gap=3, color="muted", size="footnotesize")
    a.label((-PI, -Q * 0.5), "s", pos="left", gap=4)

    top = 8.0
    b.view(-1.55, 1.75, -0.55, V * top + 0.5)
    b.arrow((-1.3, 0), (1.45, 0), color="ink", width=0.6)
    b.arrow((0, 0), (0, V * top + 0.15), color="ink", width=0.6)
    b.label((1.45, 0), "s", pos="right", gap=3)
    b.label((0, V * top + 0.15), "L_p", pos="left", gap=4)
    for x in (-1, 1):
        b.tick((x, 0), (0, 1))
        b.label((x, 0), str(x), pos="below", gap=3, color="muted", size="footnotesize")
    for y in (2, 4, 6):
        b.tick((0, V * y), (1, 0))
        b.label((0, V * y), str(y), pos="left", gap=3, color="muted", size="footnotesize")
    for th, col, crit, at, name in ((0.0, "series1", CRIT[0], 1.0, "0"), (PI, "series2", CRIT[1], None, r"\pi")):
        s = np.linspace(-1.25, 1.35, 201)
        y = dist(th, s)
        s, y = s[y <= top], y[y <= top]
        b.path(np.stack([s, V * y], axis=-1), color=col, width=1.3)
        b.point((crit[0], V * crit[1]), color=col, r=2.2)
        if th == 0:
            b.label((at, V * float(dist(th, at))), rf"\theta = {name}", pos="right", gap=6, color=col)
        else:
            b.label((s[-1], V * y[-1]), rf"\theta = {name}", pos="above", gap=4, color=col)
