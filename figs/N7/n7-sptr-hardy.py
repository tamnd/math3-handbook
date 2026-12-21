"""N7, Chapter 8, fig:sptr-hardy. The modulus of the eigenvector 1/(1 - wz) of the left shift on H^2, for w = 1/2.

The modulus is 2/|z - 2|, so the level curve for the value v is the circle about 2 of the radius 2/v. On the closed
unit disc, |z - 2| runs from 1 to 3, and the modulus from 2/3 to 2. The program draws the arcs of the level circles
inside the disc and shades the parts of the disc where the modulus is at least each value. It checks that the points
of each arc have the modulus v and lie in the disc, and that the values on the disc lie in [2/3, 2].
"""

import math

import numpy as np

from mhb.figlib import figure

W = 0.5
VALUES = [0.8, 1, 1.25, 1.5, 1.75]


def modulus(z):
    return abs(1 / (1 - W * z))


def level_arc(v, n=90):
    """The arc of the circle |z - 2| = 2/v inside the unit disc, from its lower end to its upper end."""
    rho = 2 / v
    phi = math.acos(-(3 + rho * rho) / (4 * rho))
    return [2 + rho * complex(math.cos(t), math.sin(t)) for t in np.linspace(2 * math.pi - phi, phi, n)]


def region(v, n=90):
    """The part of the closed disc where the modulus is at least v: the level arc and the arc of the unit circle
    inside the level circle."""
    arc = level_arc(v, n)
    a0, a1 = math.atan2(arc[0].imag, arc[0].real), math.atan2(arc[-1].imag, arc[-1].real)
    rim = [complex(math.cos(t), math.sin(t)) for t in np.linspace(a1, a0, n)]
    return arc + rim[1:-1]


for v in VALUES:
    arc = level_arc(v)
    assert all(abs(modulus(z) - v) < 1e-12 and abs(z) <= 1 + 1e-12 for z in arc)
    assert all(modulus(z) >= v - 1e-12 for z in region(v))
GRID = [complex(x, y) for x in np.linspace(-1, 1, 81) for y in np.linspace(-1, 1, 81) if x * x + y * y <= 1]
assert 2 / 3 - 1e-12 <= min(map(modulus, GRID)) and max(map(modulus, GRID)) <= 2 + 1e-12

ALT = ("The closed unit disc, shaded in bands that grow darker towards the point 1 on its rim. The bands are cut by "
       "five arcs, the level curves for 0.8, 1, 1.25, 1.5 and 1.75. Each arc is part of a circle about the point 2, "
       "and the arcs for larger values lie closer to 1. A cross outside the disc marks the pole at 2.")


@figure("n7-sptr-hardy", size=(2.9, 2.2), aspect="equal", alt=ALT)
def hardy(c):
    c.view(-1.15, 2.25, -1.15, 1.15)
    for i, v in enumerate(VALUES):
        pts = [(z.real, z.imag) for z in region(v)]
        c.region(pts, color="accent", k=0.9 - 0.13 * i)
    c.circle((0, 0), 1, color="ink", width=0.8)
    c.segment((-1.15, 0), (2.25, 0), color="muted", width=0.4)
    for v in VALUES:
        c.path([(z.real, z.imag) for z in level_arc(v)], color="accent", width=0.7)
        top = level_arc(v)[-1]
        c.label((top.real, top.imag), f"{v:g}", pos=math.degrees(math.atan2(top.imag, top.real)), size="scriptsize",
                color="accent", gap=1.5)
    d = 0.07
    c.segment((2 - d, -d), (2 + d, d), color="ink", width=0.9)
    c.segment((2 - d, d), (2 + d, -d), color="ink", width=0.9)
    c.label((2, 0), "2", pos="below", size="scriptsize", gap=4)
    c.label((-1, 0), "-1", pos="below left", size="scriptsize", gap=1.5)
    c.label((1, 0), "1", pos="below left", size="scriptsize", gap=1.5)
