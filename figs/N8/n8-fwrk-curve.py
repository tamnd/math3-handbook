"""N8, Chapter 4, fig:fwrk-curve. A closed curve, its partial sums, and the ellipses of its pairs of coefficients.

z = e^{i theta} + 0.3 e^{-i theta} + 0.15 i e^{2 i theta} + 0.05 e^{-2 i theta} + 0.03 e^{3 i theta}
+ 0.08 e^{-3 i theta}. By prop:fwrk-area its signed area is pi sum n |c_n|^2 = 2.93268, the sum of the area
pi (1 - 0.09) = 2.85885 of S_1 z and the signed areas 2 pi (0.15^2 - 0.05^2) = 0.12566 and
3 pi (0.03^2 - 0.08^2) = -0.05184 of the pairs n = +-2 and n = +-3. Its length, by the trapezoid rule with 20000 points,
is L = 6.80456, so 4 pi A / L^2 = 0.79593. The program checks the areas against the shoelace formula on 20000 points,
checks that the velocity does not vanish, and checks that the curve does not cross itself (no two of 600 chords
meet). The right panel draws the two pairs enlarged 5 times, with arrows in the direction of increasing theta.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PI = math.pi
C = {1: 1.0, -1: 0.3, 2: 0.15j, -2: 0.05, 3: 0.03, -3: 0.08}


def z(coef, th):
    return sum(c * np.exp(1j * n * th) for n, c in coef.items())


def dz(coef, th):
    return sum(1j * n * c * np.exp(1j * n * th) for n, c in coef.items())


def shoelace(w):
    return 0.5 * float(np.sum(w.real * np.roll(w.imag, -1) - np.roll(w.real, -1) * w.imag))


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def crosses(w):
    m = len(w)
    p = np.stack([w.real, w.imag], axis=1)
    for i in range(m):
        a, b = p[i], p[(i + 1) % m]
        for j in range(i + 2, m):
            if (j + 1) % m == i:
                continue
            c, d = p[j], p[(j + 1) % m]
            d1 = cross(b - a, c - a)
            d2 = cross(b - a, d - a)
            d3 = cross(d - c, a - c)
            d4 = cross(d - c, b - c)
            if d1 * d2 < 0 and d3 * d4 < 0:
                return True
    return False


TH = np.linspace(0, 2 * PI, 20001)[:-1]
L = float(np.mean(np.abs(dz(C, TH)))) * 2 * PI
A = PI * sum(n * abs(c) ** 2 for n, c in C.items())
PAIR2 = {2: C[2], -2: C[-2]}
PAIR3 = {3: C[3], -3: C[-3]}
S1 = {1: C[1], -1: C[-1]}
S2 = {**S1, **PAIR2}
assert (round(L, 5), round(A, 5), round(4 * PI * A / L ** 2, 5)) == (6.80456, 2.93268, 0.79593)
assert abs(shoelace(z(C, TH)) - A) < 1e-6
for part, want in ((S1, 2.85885), (PAIR2, 0.12566), (PAIR3, -0.05184)):
    a = PI * sum(n * abs(c) ** 2 for n, c in part.items())
    assert round(a, 5) == want and abs(shoelace(z(part, TH)) - a) < 1e-6
assert float(np.min(np.abs(dz(C, TH)))) > 0.1
assert not crosses(z(C, np.linspace(0, 2 * PI, 601)[:-1]))

ALT = ("Two panels. Left: a closed curve that looks like a dented ellipse, drawn solid, with its first partial sum, "
       "a dashed ellipse with semi-axes 1.3 and 0.7, and its second partial sum, dotted, close to the curve. Right: "
       "two small ellipses enlarged 5 times: the one of the pair n = 2, -2 run counterclockwise with signed area "
       "0.12566, and the one of the pair n = 3, -3 run clockwise with signed area -0.05184.")


@figure("n8-fwrk-curve", size=(FULL, 2.3), panels=2, share=False, ratios=(1.3, 1), alt=ALT)
def curve(left, right):
    th = np.linspace(0, 2 * PI, 721)
    for coef, col, dash, w in ((S1, "series2", "dashed", 0.8), (S2, "series3", "dotted", 0.8),
                               (C, "series1", "solid", 1.2)):
        pts = z(coef, th)
        left.path(np.stack([pts.real, pts.imag], axis=1), color=col, width=w, dash=dash)
    left.point((0, 0), r=1.0, color="muted")
    p = z(C, np.array([0.0]))[0]
    left.label((p.real, p.imag), "z", pos="right", size="scriptsize", color="series1", gap=3)
    q = z(S1, np.array([PI / 2]))[0]
    left.label((q.real, q.imag), "S_1 z", pos="above", size="scriptsize", color="series2", gap=3)
    left.caption = r"$z$, $S_1 z$ and $S_2 z$"
    for coef, cx, col, area in ((PAIR2, -0.85, "series1", "0.12566"), (PAIR3, 0.85, "series2", "-0.05184")):
        pts = 5 * z(coef, th)
        right.path(np.stack([cx + pts.real, pts.imag], axis=1), color=col, width=0.9)
        n = max(coef)
        t0 = PI / (4 * n)
        a, b = 5 * z(coef, np.array([t0, t0 + 0.08]))
        right.arrow((cx + a.real, a.imag), (cx + b.real, b.imag), color=col, width=0.8)
        right.label((cx, -1.25), rf"\mathcal{{A}} = {area}", pos="center", size="scriptsize", color=col)
        right.point((cx, 0), r=0.8, color="muted")
    right.caption = r"$n = \pm 2$ and $n = \pm 3$, times $5$"
