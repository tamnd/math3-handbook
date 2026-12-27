"""G16, Chapter 6, fig:redu-cone. The reduced space of C^2 with the weights 1 and 2: a sphere with a cone point.

The left panel is the disc of z_1. The right panel is a cone with the half angle 30 degrees, closed by a part of a
sphere that touches it. The program asserts that the total angle of this cone is pi, that the profile has no corner
at the seam, and that z_1 and -z_1 lie on one orbit while z_1 and i z_1 do not.
"""

import math

import numpy as np

from mhb.figlib import figure, style

HALF = math.radians(30)
assert math.isclose(2 * math.pi * math.sin(HALF), math.pi)
C = 1.0


def level(z1):
    """The point of the level mu = C over z_1 with z_2 > 0."""
    return np.array([z1, math.sqrt((C - math.pi * abs(z1) ** 2) / (2 * math.pi))])


act = lambda t, z: np.array([np.exp(-2j * math.pi * t) * z[0], np.exp(-4j * math.pi * t) * z[1]])
Z = 0.3 * np.exp(0.6j)
times = np.arange(4000) / 4000
meet = lambda w: min(np.abs(act(t, level(Z)) - level(w)).max() for t in times)
assert meet(-Z) < 1e-9 and meet(1j * Z) > 0.1

# the profile (radius, height): the tip at 0, the cone up to the seam, then an arc of the circle with center (0, H)
RAD, H = 0.62, 0.62 / math.sin(HALF)
SEAM = np.array([RAD * math.cos(HALF), H - RAD * math.sin(HALF)])
assert math.isclose(SEAM[0] / SEAM[1], math.tan(HALF))
assert math.isclose(np.dot(SEAM - [0, H], SEAM), 0, abs_tol=1e-12)

ALT = ("Two panels. On the left a disc with an orange boundary. Two blue dots lie opposite to each other, and two purple "
       "dots as well, and one half of the disc is shaded. On the right a drop with a sharp point at the bottom and a "
       "round top. The top has an orange dot, and one blue and one purple dot lie on the drop.")


@figure("g16-redu-cone", size=(4.8, 2.4), panels=2, alt=ALT)
def draw(a, b):
    w = np.linspace(0, math.pi, 90)
    a.region(np.stack([np.cos(w), np.sin(w)], axis=-1), color="series3", k=0.8)
    a.path([(-1, 0), (1, 0)], color="muted", width=style.CTRL, dash="dashed")
    a.circle((0, 0), 1, color="series2", width=1.5)
    for ang, r, col in ((40, 0.55, "series1"), (115, 0.75, "series4")):
        p = r * np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))])
        a.point(p, color=col, r=2.4)
        a.point(-p, color=col, r=2.4)
    a.point((0, 0), color="ink", r=2.2)
    a.label((0, 0), "0", pos="below", size="footnotesize")
    a.view(-1.25, 1.25, -1.2, 1.2)
    y0 = -(H + RAD) / 2
    phi = np.linspace(-HALF, math.pi + HALF, 120)
    arc = np.stack([RAD * np.cos(phi), H + RAD * np.sin(phi)], axis=-1)
    assert np.allclose(arc[0], SEAM)
    out = np.concatenate([[(0.0, 0.0)], arc, [(0.0, 0.0)]]) + [0, y0]
    b.region(out, color="series3", k=0.85)
    b.path(out, color="ink", width=style.VECTOR)
    for h in (0.45, H):
        r = h * math.tan(HALF) if h < SEAM[1] else math.sqrt(RAD**2 - (h - H) ** 2)
        t = np.linspace(0, math.pi, 50)
        b.path(np.stack([r * np.cos(t), y0 + h - 0.22 * r * np.sin(t)], axis=-1), color="muted", width=style.CTRL)
        b.path(np.stack([r * np.cos(t), y0 + h + 0.22 * r * np.sin(t)], axis=-1), color="muted", width=style.CTRL,
               dash="dashed")
    b.point((0, y0), color="ink", r=2.2)
    b.point((0, y0 + H + RAD), color="series2", r=2.6)
    b.point((0.2, y0 + 0.75), color="series1", r=2.4)
    b.point((-0.25, y0 + 1.2), color="series4", r=2.4)
    b.view(-1.25, 1.25, -1.2, 1.2)
    a.caption = "the disc of $z_1$"
    b.caption = "the quotient"
