"""F6, Chapter 1, fig:cat-slice. A morphism of the slice category Top/S^1.

(a) A morphism of C/X from p: A → X to q: B → X is a morphism f: A → B with q ∘ f = p. (b) The real line as a
space over the circle S^1, by t ↦ e^{2πit}: the line is drawn as a helix that winds over the circle. (c) The circle
as a space over itself, by z ↦ z^2: the upper curve goes twice round. The map f(t) = e^{πit} from the line to the
upper circle is a morphism from (b) to (c), since (e^{πit})^2 = e^{2πit}. The program checks this equation at many
points, and draws the curves from the same formulas: a point at angle θ and height h is drawn at
(cos θ, 0.35 sin θ + h).
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

from _f6 import Diagram

for k in range(-40, 41):
    t = k / 10
    f = cmath.exp(1j * math.pi * t)
    assert abs(f ** 2 - cmath.exp(2j * math.pi * t)) < 1e-12 and abs(abs(f) - 1) < 1e-12

TILT = 0.35


def proj(theta, h):
    return (math.cos(theta), TILT * math.sin(theta) + h)


def curve(c, thetas, heights, color="ink", width=1.0):
    """A curve over the circle, with the parts at the back (sin θ > 0) drawn dashed and light."""
    pts = [proj(t, h) for t, h in zip(thetas, heights)]
    back = [math.sin(t) > 0 for t in thetas]
    start = 0
    for i in range(1, len(pts) + 1):
        if i == len(pts) or back[i] != back[start]:
            seg = pts[start:min(i + 1, len(pts))]
            if back[start]:
                c.path(seg, color="muted", width=0.5, dash="dashed")
            else:
                c.path(seg, color=color, width=width)
            start = i


def base(c):
    th = np.linspace(0, 2 * math.pi, 145)
    curve(c, th, [0.0] * len(th), color="ink", width=0.9)
    c.label((1.05, 0.0), "S^1", pos="right", size="footnotesize")


ALT = ("Three panels. (a) A triangle: A goes to B by f, A goes down to X by p, B goes down to X by q. (b) A helix "
       "that winds three times above a circle, with an arrow down to the circle. (c) A closed curve that goes twice "
       "round above a circle, with an arrow down labelled z goes to z squared.")


@figure("f6-cat-slice", size=(FULL, 1.6), panels=3, ratios=(1, 1, 1), alt=ALT)
def slice_(pa, pb, pc):
    d = Diagram(pa)
    d.obj("A", (0.0, 0.0))
    d.obj("B", (1.4, 0.0))
    d.obj("X", (0.7, -1.2))
    d.arr("A", "B", "f", color="accent")
    d.arr("A", "X", "p", side="right")
    d.arr("B", "X", "q", side="left")
    pa.caption = "a morphism of $\\mathcal{C}/X$"
    base(pb)
    th = np.linspace(-3 * math.pi, 3 * math.pi, 600)
    curve(pb, th, 1.4 + 0.12 * th / math.pi, color="accent", width=1.1)
    pb.arrow((0.0, 0.95), (0.0, 0.45), color="ink", label=r"e^{2\pi i t}", pos="right", at=0.45)
    pb.caption = r"$\mathbb{R}$ over $S^1$"
    base(pc)
    th = np.linspace(0, 4 * math.pi, 600)
    curve(pc, th, 1.4 + 0.18 * np.cos(th / 2), color="accent", width=1.1)
    pc.arrow((0.0, 0.95), (0.0, 0.45), color="ink", label=r"z \mapsto z^2", pos="right", at=0.45)
    pc.caption = r"$S^1$ over $S^1$"
