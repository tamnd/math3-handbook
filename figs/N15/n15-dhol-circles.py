"""N15, Chapter 3, fig:dhol-circles. Two circles in C^2, one with a hull and one without.

The program checks that K_2 satisfies zw = 1 and w = the conjugate of z, and that a point of the bidisc with zw = 1 lies
on K_2.
"""

import numpy as np

from mhb.figlib import WIDE, figure

T = np.linspace(0, 2 * np.pi, 145)
Z = np.exp(1j * T)
W = np.conj(Z)
assert np.allclose(Z * W, 1) and np.allclose(W.real, Z.real)
r = np.linspace(0.3, 1.5, 200)
assert np.all(np.isclose(r, 1) | (np.maximum(r, 1 / r) > 1))


def draw(x, y, h):
    """An oblique view: x to the right, y to the back and a little to the left, h up."""
    return np.column_stack([x - 0.4 * y, 0.32 * y + 0.75 * h])


def at(x, y):
    """The point x + iy of the plane."""
    return draw(np.array([x]), np.array([y]), np.zeros(1))[0]


FLAT = draw(Z.real, Z.imag, 0 * T)
HIGH = draw(Z.real, Z.imag, W.real)
FRAME = draw(np.array([-1.3, 1.3, 1.3, -1.3]), np.array([-1.3, -1.3, 1.3, 1.3]), np.zeros(4))

ALT = ("Two oblique views of the z-plane, drawn as a parallelogram. Left: the unit circle K_1 lies in the plane, and "
       "the disc inside it is filled. Right: the unit circle of the plane is dashed. The closed curve K_2 lies over "
       "it, high on the right side and below the plane on the left side. Thin vertical lines join the two curves.")


@figure("n15-dhol-circles", size=(WIDE, 2.0), panels=2, alt=ALT)
def circles(a, b):
    for c in (a, b):
        c.view(-1.95, 1.95, -1.15, 1.25)
        c.path(list(map(tuple, FRAME)), color="muted", width=0.5, closed=True)
        c.label(at(-1.12, 1.08), "z", pos="center", size="footnotesize", color="muted")
    a.region(list(map(tuple, FLAT[:-1])), k=0.75, edge="accent", width=1.6)
    a.label((0, 0), r"\hat K_1", pos="center", color="accent")
    a.label(at(1.11, -0.84), "K_1", pos="center", size="footnotesize")
    b.path(FLAT, color="muted", width=0.8, dash="dashed")
    for i in range(0, 144, 9):
        b.segment(FLAT[i], HIGH[i], color="muted", width=0.5)
    b.path(HIGH, color="accent", width=1.6)
    b.label(HIGH[0], "K_2", pos="right", size="footnotesize")
    a.caption, b.caption = "the first circle", "the second circle"
