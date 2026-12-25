"""G8, Chapter 11, fig:rsym-transvection.

The disc model with the geodesic c on the horizontal diameter. Left: a flag at c(0), its image under the symmetry at
c(0) (light), and the image of that one under the symmetry at c(t/2), for t = 1.6. Right: the images of the flag under
the transvections for t = -1.6, 0 and 1.6, and the orbits of the points at the distance 0.8 above c, on c, and 1.2 below.

The program checks that the product of the two symmetries is the translation by 1.6 along c.
"""

import cmath
import math

import numpy as np

from g8chadkit import Disc, at, dist, move
from g8rsymkit import flag
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

T = 1.6


def sym(c, z):
    return move(c, -move(-c, z))


def expo(c, v):
    r = math.hypot(*v)
    return move(c, cmath.rect(math.tanh(r / 2), math.atan2(v[1], v[0])))


F = flag(h=0.62, w=0.5)
L0 = at(T / 2, 180)
START = [[expo(L0, v) for v in part] for part in F]
MID = [[sym(L0, z) for z in part] for part in START]
END = [[sym(0j, z) for z in part] for part in MID]
SHIFT = complex(math.tanh(T / 2))
for part, image in zip(START, END):
    assert all(abs(move(SHIFT, z) - w) < 1e-12 for z, w in zip(part, image))
assert abs(dist(L0, -L0) - T) < 1e-12
ALT = ("Two discs with a horizontal diameter. On the left three flags: an upright one, a pale one upside down below it, and an "
       "upright one further along the diameter. On the right three upright flags along the diameter, and dashed arcs above "
       "and below it.")


def put(ax, parts, color, k, pole="ink"):
    pole_pts, cloth = [[(z.real, z.imag) for z in part] for part in parts]
    ax.path(cloth, color=color, width=0.8, closed=True, fill=tint(color, k))
    ax.path(pole_pts, color=pole, width=1.3)


@figure("g8-rsym-transvection", size=(FULL, 2.55), panels=2, alt=ALT)
def picture(a, b):
    d = Disc(a)
    d.seg(-1 + 0j, 1 + 0j, color="series1", width=1.2)
    put(a, START, "series2", 0.55)
    put(a, MID, "muted", 0.75, pole="muted")
    put(a, END, "series2", 0.55)
    d.dot(L0, r=1.6)
    d.label(L0, r"\gamma(0)", pos="above left", gap=2)
    d.dot(0j, r=1.6)
    d.label(0j, r"\gamma(\frac{t}{2})", pos="below", gap=5)
    d.dot(-L0, r=1.6)
    d.label(-L0, r"\gamma(t)", pos="below", gap=5)
    d = Disc(b)
    d.seg(-1 + 0j, 1 + 0j, color="series1", width=1.2)
    for z in (at(0.8, 90), at(1.2, -90)):
        d.path([move(complex(math.tanh(t / 2)), z) for t in np.linspace(-9, 9, 121)], color="series3", width=1.1,
               dash="densely dashed")
    for t in (-T, 0.0, T):
        g = complex(math.tanh(t / 2))
        put(b, [[move(g, expo(0j, v)) for v in part] for part in F], "series2", 0.55)
        for z in (0j, at(0.8, 90), at(1.2, -90)):
            d.dot(move(g, z), r=1.5)
    d.label(0.86 + 0j, r"\gamma", pos="below", gap=4, color="series1")
