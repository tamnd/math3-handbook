"""N15, Chapter 4, fig:plsh-tube. The real parts of a disc whose boundary lies in the tube over an annulus.

The program checks the size of the real parts on the boundary circles, and that the image of the disc for t = 1 lies
between two parabolas.
"""

import numpy as np

from mhb.figlib import figure, tint


def real_part(t, zeta):
    return np.stack([1.5 - t ** 2 - t ** 2 * (zeta ** 2).real, 1.5 * t * zeta.real], axis=-1)


T, TH = np.meshgrid(np.linspace(0, 1, 201), np.linspace(0, 2 * np.pi, 721))
Q = np.sum(real_part(T, np.exp(1j * TH)) ** 2, axis=-1)
assert Q.min() >= 351 / 256 - 1e-9 and np.isclose(Q.max(), 2.5) and np.isclose(Q.min(), 351 / 256, atol=1e-4)
rng = np.random.default_rng(4)
z = np.sqrt(rng.random(4000)) * np.exp(2j * np.pi * rng.random(4000))
im = real_part(1.0, z)
A2 = (im[:, 1] / 1.5) ** 2
assert np.all(im[:, 0] >= 0.5 - A2 - 1e-9) and np.all(im[:, 0] <= 1.5 - 2 * A2 + 1e-9)
C = np.linspace(-1, 1, 81)
OUTER = np.column_stack([1.5 - 2 * C ** 2, 1.5 * C])
INNER = np.column_stack([0.5 - C ** 2, 1.5 * C])

ALT = ("The ring between the circles of radius 1 and 2 around 0 is lightly shaded. An arc of a parabola with the "
       "vertex (1.5, 0) opens to the left and ends at the points (-0.5, 1.5) and (-0.5, -1.5). It stays in the ring. "
       "A darker region between this arc and a second curve through (0.5, 0) enters the inner disc. An arrow on the "
       "horizontal axis goes from the dot at 1.5 to the dot at 0.5.")


@figure("n15-plsh-tube", size=(2.8, 2.8), alt=ALT)
def tube(c):
    c.view(-2.15, 2.75, -2.15, 2.4)
    c.circle((0, 0), 2, color=None, fill=tint("accent", 0.86), layer=1)
    c.circle((0, 0), 1, color=None, fill="white", layer=1)
    c.path([*map(tuple, OUTER), *map(tuple, INNER[::-1])], color=None, closed=True, fill=tint("accent", 0.58), layer=1)
    c.path([(-2.1, 0), (2.25, 0)], color="muted", width=0.5, arrow="->")
    c.path([(0, -2.1), (0, 2.2)], color="muted", width=0.5, arrow="->")
    c.label((2.25, 0), "x_1", pos="right", size="footnotesize")
    c.label((0, 2.2), "x_2", pos="right", size="footnotesize")
    c.circle((0, 0), 2, color="ink", width=0.8)
    c.circle((0, 0), 1, color="ink", width=0.8)
    c.path(OUTER, color="accent", width=1.5)
    c.arrow((1.5, 0), (0.56, 0), width=1.0)
    c.point((1.5, 0), r=2.0)
    c.point((0.5, 0), r=2.0)
    c.label((1.5, 0), r"\frac32", pos="below right", size="footnotesize")
    c.label((0.5, 0), r"\frac12", pos="below left", size="footnotesize")
    c.label((-1.45, 0.45), r"\omega", pos="center")
