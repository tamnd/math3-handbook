"""G16, Chapter 4, fig:lagr-equator. An equator that its image must meet, and a circle that its image avoids.

The unit sphere is seen from 25 degrees above the equator, with the area form d theta wedge dh. (a) The image is the
curve h = u(theta) with an odd smooth function u that is zero on the back, so the two regions have the same area,
which the program asserts. (b) The circle h = 1/2 and its image under the rotation by pi around the horizontal axis of
the page, which the program asserts to be the circle h = -1/2.
"""

import math

import numpy as np

from mhb.figlib import figure, style

EL = math.radians(25)
VIEW = np.array([math.cos(EL), 0.0, math.sin(EL)])
TH = np.linspace(-math.pi, math.pi, 721)
END = 1.45


def space(th, h):
    r = np.sqrt(1 - np.asarray(h, float) ** 2)
    return np.array([r * np.cos(th), r * np.sin(th), h + 0 * r + 0 * np.asarray(th)])


def flat(p):
    return np.array([p[1], -math.sin(EL) * p[0] + math.cos(EL) * p[2]]).T


def u(th):
    th = np.asarray(th, float)
    s = np.minimum(np.abs(th) / END, 1 - 1e-9)
    return 0.72 * np.sin(1.9 * th) * np.exp(1 - 1 / (1 - s * s)) * (np.abs(th) < END)


up, down = TH[TH >= 0], TH[TH <= 0]
trap = lambda y, x: float(np.sum((y[1:] + y[:-1]) * np.diff(x)) / 2)
above, below = trap(u(up), up), trap(u(down), down)
assert above > 0.2 and math.isclose(above, -below)
assert np.all(u(up) >= 0) and np.all(u(down) <= 0) and np.abs(u(TH)).max() < 1
lit = np.abs(TH) < 1.4
assert np.all(VIEW @ space(TH[lit], u(TH[lit])) > 0)
turn = np.diag([-1.0, 1.0, -1.0])      # the rotation by pi around the second axis, which lies in the page
assert math.isclose(np.linalg.det(turn), 1) and np.allclose((turn @ space(TH, 0.5 + 0 * TH))[2], -0.5)
assert np.allclose(flat(np.array([0.0, 1.0, 0.0])), [1, 0])

ALT = ("Two spheres. On the left the equator is a black circle, and its hidden half is dashed. A blue curve leaves"
       " it on the front, runs below it on the left part and above it on the right part, and crosses it in the "
       "middle of the front. The two regions between the curves are shaded. On the right a black circle in the "
       "upper half of the sphere and a blue circle in the lower half, both with the hidden part dashed, and a dashed "
       "horizontal line through the center that sticks out on both sides.")


def split(p):
    """The parts of a curve on the sphere, each with a mark for the visible ones."""
    keep = VIEW @ p > 0
    out, run = [], [flat(p)[0]]
    for i in range(1, len(keep)):
        q = flat(p)[i]
        run.append(q)
        if keep[i] != keep[i - 1]:
            out.append((keep[i - 1], run))
            run = [q]
    return [(k, np.array(r)) for k, r in out + [(keep[-1], run)] if len(r) > 1]


def ring(c, p, color, width):
    for seen, run in split(p):
        c.path(run, color=color, width=width if seen else 0.7, dash="solid" if seen else "dashed")


@figure("g16-lagr-equator", size=(4.8, 2.4), panels=2, alt=ALT)
def equator(a, b):
    th = np.linspace(0, END, 60)
    for s in (1, -1):
        region = np.concatenate([flat(space(s * th, 0 * th)), flat(space(s * th[::-1], u(s * th[::-1])))])
        a.region(region, color="series1", k=0.72)
    ring(a, space(TH, 0 * TH), "ink", 1.2)
    on = TH[np.abs(TH) <= END]
    a.path(flat(space(on, u(on))), color="series1", width=1.4)
    a.label(flat(space(1.62, 0.0)), "E", pos="right")
    a.label(flat(space(-0.35, float(u(-0.35)))), r"\varphi(E)", pos="below right", color="series1", gap=4)
    b.path([(-1.3, 0), (1.3, 0)], color="muted", width=style.CTRL, dash="dashed")
    ring(b, space(TH, 0 * TH + 0.5), "ink", 1.2)
    ring(b, space(TH, 0 * TH - 0.5), "series1", 1.4)
    for c in (a, b):
        c.circle((0, 0), 1, color="ink", width=style.VECTOR)
        c.view(-1.36, 1.36, -1.08, 1.08)
    a.caption = "an equator and its image"
    b.caption = "a smaller circle and its image"
