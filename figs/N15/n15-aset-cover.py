"""N15, Chapter 8, fig:aset-cover. The curve z1 = t^3, z2 = t^4 over a small disc around 1/2 in |z1| < 1."""

import numpy as np

from mhb.figlib import FULL, figure, tint

CENTER, R = 0.5, 0.2
CIRCLE = CENTER + R * np.exp(2j * np.pi * np.arange(90) / 90)
OMEGA = np.exp(2j * np.pi / 3)


def sheets(z1):
    t = z1 ** (1 / 3)
    out = [(OMEGA**k * t) ** 4 for k in range(3)]
    assert all(np.allclose(z2**3, z1**4) for z2 in out)
    return out


def plane(z):
    return np.column_stack([np.real(z), np.imag(z)])


PARTS, MIDDLE = sheets(CIRCLE), sheets(np.array([CENTER + 0j]))
ALT = ("On the left, the unit circle and in it a small disc around the point one half, to the right of 0. On the "
       "right, three small regions of the same form around the point 0, one on the right, one above left and one "
       "below left, each with a point in it.")


@figure("n15-aset-cover", size=(FULL, 2.4), panels=2, alt=ALT)
def draw(a, b):
    for c, k in ((a, 1), (b, 2)):
        c.axes(-1.1, 1.3, -1.1, 1.1, xlabel=rf"\operatorname{{Re}} z_{k}", ylabel=rf"\operatorname{{Im}} z_{k}",
               xticks=[], yticks=[], over=0.15, zero="")
        c.circle((0, 0), 1, color="ink", width=0.7, dash="dashed")
    a.polygon(plane(CIRCLE), fill=tint("accent", 0.75), color="accent", width=1.2)
    a.point((CENTER, 0), color="ink", r=1.8)
    a.label((CENTER, R), "U'", pos="above", gap=3)
    for part, m in zip(PARTS, MIDDLE):
        b.polygon(plane(part), fill=tint("accent", 0.75), color="accent", width=1.2)
        b.point(plane(m)[0], color="ink", r=1.8)
    a.caption = "the disc $U'$"
    b.caption = "three sheets"
