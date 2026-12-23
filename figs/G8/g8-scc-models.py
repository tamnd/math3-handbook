"""G8, Chapter 10, fig:scc-models.

The equilateral triangles of area 1 for K = 1, 0 and -1. The angle is (pi + K)/3, and the circumradius R satisfies
cs_k(R) = cot(pi/3) cot(theta/2). The sides are drawn point by point in the projection from the centre that keeps the
angles at the centre and the distances from the centre. All three have the same scale.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def ambient(k, r, t):
    if k > 0:
        return np.array([math.sin(r) * math.cos(t), math.sin(r) * math.sin(t), math.cos(r)])
    if k < 0:
        return np.array([math.sinh(r) * math.cos(t), math.sinh(r) * math.sin(t), math.cosh(r)])
    return np.array([r * math.cos(t), r * math.sin(t), 1.0])


def flat(k, x):
    """The projection from the centre (0, 0, 1)."""
    if k == 0:
        return x[:2]
    q = x[2] / math.sqrt(x[2] ** 2 + k * (x[0] ** 2 + x[1] ** 2))
    r = math.acos(q) if k > 0 else math.acosh(q)
    return r * x[:2] / np.linalg.norm(x[:2])


def triangle(k):
    th = (math.pi + k) / 3
    if k == 0:
        R = math.sqrt(4 / (3 * math.sqrt(3)))
    else:
        c = 1 / (math.tan(math.pi / 3) * math.tan(th / 2))
        R = math.acos(c) if k > 0 else math.acosh(c)
    V = [ambient(k, R, math.radians(90 + 120 * i)) for i in range(3)]
    side = []
    for i in range(3):
        p, q = V[i], V[(i + 1) % 3]
        side += [flat(k, p + (q - p) * s) for s in np.linspace(0, 1, 40, endpoint=False)]
    return th, R, side


DATA = [(k, *triangle(k)) for k in (1, 0, -1)]
for (k, th, R, _), deg in zip(DATA, (79.1, 60, 40.9)):
    assert abs(math.degrees(th) - deg) < 0.05
    print("K =", k, "angle", round(math.degrees(th), 3), "circumradius", round(R, 5))
ALT = ("Three equilateral triangles with a common scale. The sides of the first bulge outward, those of the second are "
       "straight, and those of the third bend inward. The angles are 79.1, 60 and 40.9 degrees.")


@figure("g8-scc-models", size=(FULL, 2.1), panels=3, share=True, alt=ALT)
def picture(*axes):
    names = (r"S^2,\ K = 1", r"\mathbb{R}^2,\ K = 0", r"\mathbb{H}^2,\ K = -1")
    for a, (k, th, R, side), name, colour in zip(axes, DATA, names, ("series1", "ink", "series2")):
        if colour == "ink":
            a.region(side, color="muted", k=0.85)
        else:
            a.region(side, color=colour, k=0.8)
        a.path(side, closed=True, color=colour, width=1.3)
        a.point((0, 0), r=1.4)
        text = rf"{math.degrees(th):.1f}^\circ" if k else r"60^\circ"
        a.label((0, R - (0.34 if k >= 0 else 0.5)), text, pos="center", size="footnotesize")
        a.label((0, -0.62), name, pos="below", size="small")
