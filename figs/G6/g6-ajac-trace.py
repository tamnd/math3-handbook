"""G6, Chapter 7, fig:ajac-trace. The divisors f^*[t] of f = wp' on the torus C/(Z + iZ) when t moves on a path.

The function wp'(z) = -2 pi^3 sum_n cos(pi(z + ni))/sin(pi(z + ni))^3 has degree 3. The path is
t(s) = (-48 + 96 s) + i(-14 + 34 s + 12 sin(2 pi s)), 0 <= s <= 1. Newton's method follows the three solutions of
wp'(z) = t(s). The program checks that the solutions stay different, that their sum is a constant in C, and that this
constant is a point of the lattice. Panel (b) is the square with the corners -i/4 and 1 + 3i/4; a curve that
leaves it by a side comes back at the other side.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

PI = math.pi
SHIFTS = [n * 1j for n in range(-5, 6)]


def f(z):
    return -2 * PI ** 3 * sum(cmath.cos(PI * (z + w)) / cmath.sin(PI * (z + w)) ** 3 for w in SHIFTS)


def df(z):
    return 2 * PI ** 4 * sum((1 + 2 * cmath.cos(PI * (z + w)) ** 2) / cmath.sin(PI * (z + w)) ** 4 for w in SHIFTS)


assert abs(f(0.31 + 0.2j) - f(1.31 + 1.2j)) < 1e-6 and max(abs(f(z)) for z in (0.5, 0.5j, 0.5 + 0.5j)) < 1e-6


def t_of(s):
    return complex(-48 + 96 * s, -14 + 34 * s + 12 * math.sin(2 * PI * s))


def newton(z, t):
    for _ in range(60):
        d = (f(z) - t) / df(z)
        z -= d
        if abs(d) < 1e-13:
            break
    assert abs(f(z) - t) < 1e-6
    return z


def mod(z):
    return complex(z.real % 1, (z.imag + 0.25) % 1 - 0.25)


start = []
for u in np.linspace(0.06, 0.94, 12):
    for v in np.linspace(0.06, 0.94, 12):
        z = complex(u, v)
        try:
            for _ in range(80):
                z -= (f(z) - t_of(0)) / df(z)
        except (OverflowError, ZeroDivisionError):
            continue
        if abs(f(z) - t_of(0)) < 1e-8 and all(abs(cmath.exp(2j * PI * (z - w).real) - 1) + abs(z.imag % 1 - w.imag % 1)
                                               > 1e-3 for w in start):
            start.append(mod(z))
assert len(start) == 3
SS = np.linspace(0, 1, 401)
TRACK = [[z] for z in start]
for s in SS[1:]:
    for tr in TRACK:
        tr.append(newton(tr[-1], t_of(s)))
TOTAL = [sum(tr[j] for tr in TRACK) for j in range(len(SS))]
assert max(abs(w - TOTAL[0]) for w in TOTAL) < 1e-8
assert abs(TOTAL[0] - complex(round(TOTAL[0].real), round(TOTAL[0].imag))) < 1e-8
assert min(abs(a[j] - b[j]) for j in range(len(SS)) for a in TRACK for b in TRACK if a is not b) > 0.1

ALT = ("Two panels. (a) The t-plane with a curve that goes from a dot at the lower left to an arrow at the upper "
       "right. (b) A square with three curves, one solid, one dashed and one dotted, each from a "
       "dot to an arrow, that do not meet. The dashed one leaves on the right and comes back on the left. Opposite sides of the square are glued.")
CURVES = [("series1", "solid"), ("series2", "dashed"), ("series3", "dotted")]


def runs(tr):
    """The track in the square, cut where it passes a side."""
    out, cur = [], [mod(tr[0])]
    for z in tr[1:]:
        w = mod(z)
        if abs(w - cur[-1]) > 0.5:
            out.append(cur)
            cur = []
        cur.append(w)
    return [r for r in out + [cur] if len(r) > 1]


@figure("g6-ajac-trace", size=(FULL * 0.95, 2.35), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def plot(a, b):
    k = 1 / 20
    a.path([(-2.7, 0), (2.8, 0)], color="muted", width=0.5)
    a.path([(0, -1.6), (0, 1.8)], color="muted", width=0.5)
    a.label((0, 0), "0", pos="below right", size="footnotesize")
    pts = [t_of(s) * k for s in SS]
    a.path([(t.real, t.imag) for t in pts], color="ink", width=1.2)
    a.path([(t.real, t.imag) for t in pts[-6:]], color="ink", width=1.2, arrow="->")
    a.point((pts[0].real, pts[0].imag), r=1.9)
    a.label((pts[330].real, pts[330].imag), "t", pos="above left")

    b.path([(0, -0.25), (1, -0.25), (1, 0.75), (0, 0.75)], color="ink", width=0.7, closed=True)
    b.label((0, -0.25), r"-\tfrac{i}{4}", pos="below", size="footnotesize")
    b.label((1, -0.25), r"1 - \tfrac{i}{4}", pos="below", size="footnotesize")
    b.label((0, 0.75), r"\tfrac{3i}{4}", pos="above", size="footnotesize")
    for tr, (color, dash) in zip(TRACK, CURVES):
        rs = runs(tr)
        for r in rs[:-1] + [rs[-1][:-10]]:
            b.path([(z.real, z.imag) for z in r], color=color, width=1.3, dash=dash)
        b.path([(z.real, z.imag) for z in (rs[-1][-11], rs[-1][-1])], color=color, width=1.3, arrow="->")
        b.point((rs[0][0].real, rs[0][0].imag), r=1.9, color=color)
