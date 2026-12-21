"""N8, Chapter 6, fig:plch-extension. The extension of the transform from S(R^n) to L^2(R^n), as a diagram.

Two ovals stand for L^2(R^n), each with a smaller oval for the dense subspace S(R^n). Points f_1, f_2, f_3 in
S(R^n) approach a point f outside it, and their transforms approach F f in the right oval. The program places the
points on a curve with distances 1, 1/2, 1/4 between them in both ovals (the transform keeps distances), and checks
that the arrows of the transform run from left to right.
"""

import math

from mhb.figlib import FULL, figure

LEFT, RIGHT = (0.0, 0.0), (5.2, 0.0)


def chain(c0, d):
    """Points of a sequence that converges to c0 + (3.5 d, 0) scaled, at distances 1, 1/2, 1/4 (times 0.6)."""
    x, y = c0[0] - 1.2, c0[1] - 0.35
    pts = [(x, y)]
    for k in range(3):
        step = 0.6 / 2 ** k
        x += step * math.cos(d)
        y += step * math.sin(d)
        pts.append((x, y))
    return pts


P = chain(LEFT, 0.25)
Q = chain(RIGHT, 0.25)
for a, b in ((P, Q),):
    for i in range(3):
        da = math.dist(a[i], a[i + 1])
        db = math.dist(b[i], b[i + 1])
        assert abs(da - db) < 1e-12 and abs(da - 0.6 / 2 ** i) < 1e-12
assert all(q[0] > p[0] for p, q in zip(P, Q))

ALT = ("A diagram of two ovals, each labelled L^2(R^n), with a smaller oval inside labelled S(R^n). In the left "
       "oval three points f_1, f_2, f_3 of S(R^n) approach a point f; in the right oval their transforms approach "
       "the point F f. Solid arrows labelled F join f_k to their transforms, and a dashed arrow joins f to F f.")


def oval(c, cx, cy, rx, ry, **kw):
    pts = [(cx + rx * math.cos(2 * math.pi * k / 120), cy + ry * math.sin(2 * math.pi * k / 120)) for k in range(120)]
    c.path(pts, closed=True, **kw)


@figure("n8-plch-extension", size=(FULL * 0.85, 1.9), aspect="equal", alt=ALT)
def extension(c):
    for (cx, cy) in (LEFT, RIGHT):
        oval(c, cx, cy, 2.0, 1.15, color="ink", width=0.7)
        oval(c, cx - 0.45, cy - 0.2, 1.1, 0.6, color="accent", width=0.7, dash="dashed")
        c.label((cx - 1.55, cy + 0.85), r"L^2(\mathbb{R}^n)", pos="center", size="scriptsize")
        c.label((cx - 0.75, cy - 0.95), r"\mathcal{S}(\mathbb{R}^n)", pos="center", size="scriptsize",
                color="accent")
    names = ["f_1", "f_2", "f_3"]
    for i in range(3):
        c.point(P[i], label=names[i], pos="above", size="scriptsize")
        c.point(Q[i], label=r"\hat " + names[i], pos="above", size="scriptsize")
    c.point(P[3], label="f", pos="right", size="scriptsize")
    c.point(Q[3], label=r"\mathcal{F} f", pos="right", size="scriptsize")
    c.arrow((1.9, 0.55), (3.3, 0.55), label=r"\mathcal{F}", pos="above", at=0.5)
    c.arrow((2.1, -0.75), (3.1, -0.75), dash="dashed", color="accent")
