"""C6, Chapter 5, fig:ztrf-distances. The gain as a quotient of products of distances.

The filter is the one of fig:ztrf-surface. At the frequency 1 the distances from e^(i) to the zeros 1 and -1, divided
by the distances to the two poles, give the gain. The program checks this against the formula of H."""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

from _ltis import Ax
from _ztrf import at, cross, ring

POLES = [0.9 * cmath.exp(0.25j * math.pi), 0.9 * cmath.exp(-0.25j * math.pi)]
ZEROS = [1 + 0j, -1 + 0j]


def gain(w):
    z = cmath.exp(1j * w)
    return abs((1 - z**-2) / (1 - 1.8 * math.cos(math.pi / 4) / z + 0.81 * z**-2))


def quotient(w):
    z = cmath.exp(1j * w)
    return math.prod(abs(z - q) for q in ZEROS) / math.prod(abs(z - p) for p in POLES)


assert all(abs(gain(w) - quotient(w)) < 1e-9 for w in np.linspace(0, math.pi, 200))
W = 1.0

ALT = ("Left, the unit circle with two small circles at 1 and -1, two crosses inside near the angles 45 and -45 "
       "degrees, and a dot on the circle at one radian. Dashed segments go from the dot to the zeros, solid segments "
       "to the crosses, and one of these is short. Right, the gain with a sharp peak near pi/4 and a dot at 1.")


@figure("c6-ztrf-distances", size=(0.95 * FULL, 2.15), panels=2, aspect="equal", alt=ALT)
def distances(cs):
    a, b = cs
    for k in cs:
        k.view(-0.15, 2.3, -0.1, 2.0)
    ax = Ax(a, (-1.25, 1.25), (-1.25, 1.25), 1.85, 1.85, left=0.1, over=0.06)
    ring(ax, 1.0, color="muted", width=0.7)
    p = cmath.exp(1j * W)
    for q in ZEROS:
        a.segment(at(ax, p), at(ax, q), color="accent", width=1.0, dash="dashed")
        a.point(at(ax, q), hollow=True, r=2.4)
    for q in POLES:
        a.segment(at(ax, p), at(ax, q), color="ink", width=1.0)
        cross(a, at(ax, q), s=0.045, width=1.1)
    a.point(at(ax, p), color="accent", r=2.2)
    a.label(at(ax, p), r"e^{i\omega}", pos="above right", size="scriptsize")
    a.caption = "the distances"
    bx = Ax(b, (0, math.pi), (0, 11.5), 1.85, 1.7, left=0.25, low=0.1,
            xticks=[(math.pi / 4, r"\frac{\pi}{4}"), (1.0, ""), (math.pi, r"\pi")], yticks=[(5, "5"), (10, "10")],
            xlabel=r"\omega", over=0.08)
    b.label(bx(1.0, 0, dy=-0.03), "1", pos="below right", size="scriptsize", gap=1.2)
    bx.curve([(w, gain(w)) for w in np.linspace(0, math.pi, 400)], color="accent", width=1.2)
    b.point(bx(W, gain(W)), color="ink", r=2.2)
    b.caption = "the gain"
