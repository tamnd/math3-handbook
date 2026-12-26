"""G16, Chapter 2, fig:darb-heisenberg. The gluing of a cube that gives the Kodaira-Thurston manifold without t.

(a) The cube with x to the right, z up and y to the back. (b) The face x = 0 with the line z = 1/4. (c) The face x = 1
with the image of this line under (y, z) -> (y, z + y), modulo 1. The program asserts that the points (0, y, z) and
(1, y, z + y) are related by an element of the group, and that the forms dx, dy and dz - x dy agree there.
"""

import numpy as np

from mhb.figlib import figure, style

Z0 = 0.25
rng = np.random.default_rng(5)
for x, y, z in rng.random((50, 3)):
    # the element gamma with a = 1: (x, y, z) -> (x + 1, y, z + y), and its derivative
    D = np.array([[1, 0, 0], [0, 1, 0], [0, 1, 1]], float)
    forms = np.array([[1, 0, 0], [0, 1, 0], [0, -x, 1]], float)
    image = np.array([[1, 0, 0], [0, 1, 0], [0, -(x + 1), 1]], float)
    assert np.allclose(image @ D, forms, atol=1e-12)
Y = np.linspace(0, 1, 101)
W = np.mod(Z0 + Y, 1)
JUMP = 1 - Z0
assert np.allclose(W[Y < JUMP - 1e-9], Z0 + Y[Y < JUMP - 1e-9], atol=1e-12)
assert np.allclose(W[Y > JUMP + 1e-9], Z0 + Y[Y > JUMP + 1e-9] - 1, atol=1e-12)

ALT = ("Three panels. The first is a cube with the axes x, y and z, a horizontal line on its left face and two "
       "slanted pieces of a line on its right face. The second is the left face as a square, with a horizontal line at "
       "a quarter of the height. The third is the right face, with a line that rises with slope 1 from a quarter of "
       "the height to the top and goes on from the bottom.")


def flat(x, y, z):
    return (1.25 * x + 0.5 * y, z + 0.38 * y)


@figure("g16-darb-heisenberg", size=(5.3, 2.05), panels=3, share=True, ratios=(1.65, 1, 1), alt=ALT)
def cube(a, b, c):
    def seg(p, q, **kw):
        a.segment(flat(*p), flat(*q), **kw)

    for x, col in ((0, "series1"), (1, "series2")):
        a.region([flat(x, 0, 0), flat(x, 1, 0), flat(x, 1, 1), flat(x, 0, 1)], color=col, k=0.86)
    hidden = dict(color="muted", width=0.7, dash="dashed")
    for p, q in (((0, 1, 0), (1, 1, 0)), ((0, 1, 0), (0, 1, 1)), ((0, 0, 0), (0, 1, 0))):
        seg(p, q, **hidden)
    for p, q in (((0, 0, 0), (1, 0, 0)), ((0, 0, 1), (1, 0, 1)), ((0, 1, 1), (1, 1, 1)), ((0, 0, 0), (0, 0, 1)),
                 ((1, 0, 0), (1, 0, 1)), ((1, 1, 0), (1, 1, 1)), ((1, 0, 0), (1, 1, 0)), ((0, 0, 1), (0, 1, 1)),
                 ((1, 0, 1), (1, 1, 1))):
        seg(p, q, color="ink", width=style.AXIS)
    seg((0, 0, Z0), (0, 1, Z0), color="series1", width=1.4)
    seg((1, 0, Z0), (1, JUMP, 1), color="series2", width=1.4)
    seg((1, JUMP, 0), (1, 1, Z0), color="series2", width=1.4)
    a.label(flat(0.5, 0, 0), "x", pos="below")
    a.label(flat(1, 0.5, 0), "y", pos="below right")
    a.label(flat(0, 0, 0.5), "z", pos="left")
    a.caption = "the cube"
    for f, col, words in ((b, "series1", "$x = 0$"), (c, "series2", "$x = 1$")):
        f.view(-0.22, 1.12, -0.22, 1.12)
        f.region([(0, 0), (1, 0), (1, 1), (0, 1)], color=col, k=0.86, edge="ink", width=style.AXIS)
        f.label((0.5, 0), "y", pos="below")
        f.label((0, 0.5), "z", pos="left")
        f.caption = "the face " + words
    b.segment((0, Z0), (1, Z0), color="series1", width=1.4)
    c.segment((0, Z0), (JUMP, 1), color="series2", width=1.4)
    c.segment((JUMP, 0), (1, Z0), color="series2", width=1.4)
