"""C6, Chapter 5, fig:ztrf-surface. The modulus of a transfer function over the plane, and the gain on the circle.

H(z) = (1 - 1/z^2) / (1 - 1.8 cos(pi/4)/z + 0.81/z^2) has the zeros 1 and -1 and the poles 0.9 e^(+-i pi/4). The
program checks the zeros and poles, that each level line has its level, and where the gain has its maximum."""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

from _ltis import Ax
from _ztrf import at, cross, db, level_lines, ring

POLE = 0.9 * cmath.exp(0.25j * math.pi)


def H(z):
    return (z * z - 1) / ((z - POLE) * (z - POLE.conjugate()))


z = 0.3 - 1.2j
assert abs(H(z) - (1 - z**-2) / (1 - 1.8 * math.cos(math.pi / 4) / z + 0.81 * z**-2)) < 1e-12
LEVELS = [-18, -12, -6, 0, 6, 12, 18, 24]
LINES = {}
for v in LEVELS:
    LINES[v] = level_lines(lambda s: 20 * np.log10(np.abs(H(s)) + 1e-12), -1.6, 1.6, -1.6, 1.6, 127, v)
    assert LINES[v] and max(abs(db(abs(H(complex(*p)))) - v) for q in LINES[v] for p in q) < 0.75


def gain(w):
    return db(abs(H(cmath.exp(1j * w))))


TOP = max((gain(k * math.pi / 4000), k * math.pi / 4000) for k in range(1, 4000))
assert abs(TOP[1] - math.pi / 4) < 0.01 and 20 < TOP[0] < 20.8

ALT = ("Left, a plane with level lines. Closed lines surround the crosses at the two poles and the small circles at 1 "
       "and -1, and the thick unit circle passes close to the poles and through the two zeros. Right, the gain along "
       "the circle: it comes up from very low values at 0, has a sharp peak of 20.4 dB at pi/4, and falls to very low "
       "values at pi.")


@figure("c6-ztrf-surface", size=(FULL, 2.45), panels=2, aspect="equal", alt=ALT)
def surface(cs):
    a, b = cs
    for k in cs:
        k.view(-0.15, 2.35, -0.12, 2.2)
    ax = Ax(a, (-1.6, 1.6), (-1.6, 1.6), 2.05, 2.05, over=0.08, xlabel="", ylabel="")
    for v, qs in LINES.items():
        for q in qs:
            ax.curve(q[::2] + [q[-1]] if len(q) > 12 else q, color="ink" if v == 0 else "muted", width=0.45)
    ring(ax, 1.0, color="accent", width=1.4)
    for p in (POLE, POLE.conjugate()):
        cross(a, at(ax, p), s=0.045, width=1.1)
    for p in (1, -1):
        a.point(ax(p, 0), hollow=True, r=2.4)
    a.caption = "level lines of $|H|$"
    bx = Ax(b, (0, math.pi), (-24, 24), 1.85, 1.8, left=0.32, low=0.1,
            xticks=[(math.pi / 4, r"\frac{\pi}{4}"), (math.pi / 2, r"\frac{\pi}{2}"), (math.pi, r"\pi")],
            yticks=[(-12, "-12"), (12, "12"), (0, "0")], xlabel=r"\omega", ylabel=r"\mathrm{dB}", over=0.08)
    ws = [w for w in np.linspace(0, math.pi, 500)[1:-1] if gain(w) > -24]
    bx.curve([(w, gain(w)) for w in ws], color="accent", width=1.2)
    b.caption = "the gain on the circle"
