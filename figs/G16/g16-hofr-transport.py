"""G16, Chapter 11, fig:hofr-transport. Levels of a radial admissible function and their images under a shear.

The map phi(q, p) = (q, p + q^2/2) has the derivative [[1, 0], [q, 1]] of determinant 1, so it keeps the area. The
program asserts this, and that each image curve bounds the area pi rho^2 of its circle (shoelace formula), so that
the images of the six circles are the levels of K = G o phi^(-1) and nest in the same order.
"""

import math

import numpy as np

from mhb.figlib import figure

INNER, OUTER = 0.3, 0.9
RADII = np.linspace(0.4, 0.8, 6)
t = np.linspace(0, 2 * math.pi, 361)
circle = lambda r: np.stack([r * np.cos(t), r * np.sin(t)], axis=-1)
phi = lambda z: np.stack([z[:, 0], z[:, 1] + z[:, 0] ** 2 / 2], axis=-1)
area = lambda z: 0.5 * abs(np.dot(z[:-1, 0], z[1:, 1]) - np.dot(z[1:, 0], z[:-1, 1]))
for q in (-0.7, 0.2, 0.9):
    assert math.isclose(np.linalg.det(np.array([[1.0, 0.0], [q, 1.0]])), 1.0)
for r in [INNER, *RADII, OUTER]:
    assert math.isclose(area(phi(circle(r))), math.pi * r * r, rel_tol=2e-4)
    assert math.isclose(area(circle(r)), math.pi * r * r, rel_tol=2e-4)
assert INNER < RADII.min() and RADII.max() < OUTER < 1

ALT = ("Two panels. In the first, six blue concentric circles between a small dashed circle and a large dashed circle "
       "with the same center. In the second, the same eight curves after the map: each one is a closed oval that is "
       "pushed up more at its two sides than in the middle, so that the ovals look like bowls. They still nest in the "
       "same order.")


@figure("g16-hofr-transport", size=(5.0, 2.4), panels=2, share=True, alt=ALT)
def draw(a, b):
    for c, f in ((a, lambda z: z), (b, phi)):
        c.axes(-1.05, 1.05, -1.0, 1.4, xlabel="q", ylabel="p", xticks=(), yticks=(), zero="", over=0.15)
        for r in (INNER, OUTER):
            c.path(f(circle(r)), color="muted", width=0.9, dash="dashed")
        for r in RADII:
            c.path(f(circle(r)), color="series1", width=1.0)
        c.view(-1.2, 1.35, -1.1, 1.75)
