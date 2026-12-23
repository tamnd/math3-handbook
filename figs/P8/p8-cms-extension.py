"""P8, Chapter 3, fig:cms-extension. The function xi_1 xi_2 on the circle and its homogeneous extension.

In polar coordinates F = r sin(2 phi) / 2, so the level set F = c is r = 2 c / sin(2 phi). The program checks the
points of the level sets against F(x) = x_1 x_2 / |x| and the largest value 1/2 on the circle.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

LEVELS = (0.2, 0.4, 0.6)
R = 2.0


def ext(x, y):
    return x * y / np.hypot(x, y)


def level(c):
    """The part of F = c in the first quadrant inside the circle of radius R."""
    lo = math.asin(2 * c / R) / 2
    p = np.linspace(lo, math.pi / 2 - lo, 61)
    r = 2 * c / np.sin(2 * p)
    return r * np.cos(p), r * np.sin(p)


for v in LEVELS:
    assert np.allclose(ext(*level(v)), v) and math.isclose(np.hypot(*level(v)).min(), 2 * v)
S = np.linspace(0, 2 * math.pi, 3601)
assert math.isclose(ext(np.cos(S), np.sin(S)).max(), 0.5, abs_tol=1e-6)

ALT = ("(a) A sine curve with two periods between the angles 0 and 360 degrees, with the largest value one half. (b) "
       "The plane with the two axes, the origin and the unit circle. In each quadrant there are three curves that bend "
       "toward the origin and end at the distance 2 from it. The curves are solid in the first and third quadrant "
       "and dashed in the other two.")


@figure("p8-cms-extension", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def extension(a, b):
    a.axes(0, 395, -0.62, 0.62, xlabel=r"\varphi", ylabel="f", xticks=[45, 135, 225, 315], yticks=[-0.5, 0.5],
           over=0.03)
    a.curve([(float(p), math.sin(math.radians(2 * p)) / 2) for p in np.linspace(0, 360, 181)], color="accent")
    k = 1.453  # the panel is wider than high: equal scales for x and y
    b.view(-R * k, R * k, -R * 1.04, R * 1.04)
    b.segment((-2.15, 0), (2.15, 0), color="muted", width=0.4)
    b.segment((0, -R), (0, R), color="muted", width=0.4)
    for v in LEVELS:
        x, y = level(v)
        for sx, sy in ((1, 1), (-1, -1), (-1, 1), (1, -1)):
            b.curve([(float(p), float(q)) for p, q in zip(sx * x, sy * y)], color="accent", width=0.9,
                    dash="solid" if sx * sy > 0 else "dashed")
    b.path([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)], color="ink", width=1.0)
    b.point((0, 0), color="ink", r=1.3)
    a.caption = r"$f$ on the circle"
    b.caption = r"level sets of $F$ in the plane"
