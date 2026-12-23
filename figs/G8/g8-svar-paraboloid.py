"""G8, Chapter 7, fig:svar-paraboloid.

(a) The paraboloid z = (x^2 + y^2)/2 up to r = 2 with its lowest point o and a meridian. (b) The curvature K = (1 + r^2)^(-2) against the
arc length s = (r sqrt(1 + r^2) + arsinh r)/2 of the meridian, and 1/(4 s^2).

The program checks s by the rule of Simpson, K = z' z''/(r (1 + z'^2)^2) for z = r^2/2, and that s^2 K is larger than 1/4 for r >= 1 with
the values 0.3294, 0.3500, 0.2860 and 0.2625 at r = 1, 2, 5 and 10.
"""

import math

import numpy as np

from g8lcckit import Scene, grid
from g8rcurkit import Plot
from g8svarkit import simpson
from mhb.figlib import figure


def arc(r):
    return (r * math.sqrt(1 + r * r) + math.asinh(r)) / 2


def K(r):
    return (1 + r * r) ** -2.0


for r, text in ((1, "0.3294"), (2, "0.3500"), (5, "0.2860"), (10, "0.2625")):
    assert abs(arc(r) - simpson(lambda x: math.sqrt(1 + x * x), 0, r)) < 1e-9
    assert abs(K(r) - r * 1 / (r * (1 + r * r) ** 2)) < 1e-15
    assert f"{arc(r) ** 2 * K(r):.4f}" == text
assert all(arc(r) ** 2 * K(r) > 0.25 for r in np.linspace(1, 60, 600))
ALT = ("On the left a bowl with a curve from its lowest point up to the rim. On the right a solid curve that falls from 1 to almost "
       "0, and a dashed curve that comes from above, crosses it and then runs a little below it.")


@figure("g8-svar-paraboloid", size=(5.05, 2.4), panels=2, ratios=(1.0, 1.3), share=False, view=(0, 12), alt=ALT)
def picture(a, b):
    b.camera = None
    s = Scene(a)
    s.surface(grid(lambda r, t: np.array([r * math.cos(t), r * math.sin(t), r * r / 2]), 0, 2, 0, 2 * math.pi, 14, 40), color="light", width=0.05, k=(0.35, 0.95))
    s.draw()
    t0 = math.radians(25)
    a.path([(r * math.cos(t0), r * math.sin(t0), r * r / 2) for r in np.linspace(0, 2, 41)], color="series1", width=1.4)
    a.point((0, 0, 0), "o", pos="below", r=1.7)
    p = Plot(b, (0, 6), (0, 1.05), xlabel="s", W=3.0, H=2.1, xticks=[(k, str(k)) for k in (2, 4)], yticks=[(0.5, "0.5"), (1, "1")])
    p.path([(arc(r), K(r)) for r in np.linspace(0, 3.2, 121) if arc(r) <= 6], color="series1", width=1.3)
    p.f(lambda x: 1 / (4 * x * x), 0.495, 6, n=160, color="series2", width=1.1, dash="dashed")
    p.label((arc(0.55), K(0.55)), "K", pos="right", color="series1", gap=6)
    p.label((0.52, 0.93), r"\frac{1}{4s^2}", pos="right", color="series2", gap=5)
