"""N2, Chapter 6, fig:hder-hessian-shapes.

The three shapes of a quadratic function near a critical point: the bowl x^2 + y^2, the cap -x^2 - y^2 and the
saddle x^2 - y^2, each over the square |x|, |y| <= 1, as a mesh of small patches.

The method: the program computes the Hessian matrix of each function at the origin with central differences and
checks that it is diag(2, 2), diag(-2, -2) and diag(2, -2).
"""

import numpy as np

from _surf import Mesh
from mhb.figlib import FULL, figure

SHAPES = [
    (lambda x, y: x * x + y * y, (2, 2)),
    (lambda x, y: -x * x - y * y, (-2, -2)),
    (lambda x, y: x * x - y * y, (2, -2)),
]


def hessian(f, d=1e-3):
    fxx = (f(d, 0) - 2 * f(0, 0) + f(-d, 0)) / d ** 2
    fyy = (f(0, d) - 2 * f(0, 0) + f(0, -d)) / d ** 2
    fxy = (f(d, d) - f(d, -d) - f(-d, d) + f(-d, -d)) / (4 * d * d)
    return np.array([[fxx, fxy], [fxy, fyy]])


for f, (a, b) in SHAPES:
    assert np.allclose(hessian(f), np.diag([a, b]), atol=1e-6)

ALT = ("Three surfaces side by side over the same square. The first is a bowl that opens upwards, with its lowest "
       "point at the centre. The second is a cap that opens downwards, with its highest point at the centre. The "
       "third is a saddle: it rises in the direction of the x-axis and falls in the direction of the y-axis.")

N = 10


def surface(c, f, zlen=1.4):
    mesh = Mesh(c)
    mesh.axes((1.5, 1.5, zlen))
    g = np.linspace(-1, 1, N + 1)
    for i in range(N):
        for j in range(N):
            quad = [(g[i], g[j]), (g[i + 1], g[j]), (g[i + 1], g[j + 1]), (g[i], g[j + 1])]
            mesh.cell([(x, y, f(x, y)) for x, y in quad], fill="accent", k=0.55, opacity=0.9, width=0.3)
    mesh.draw()
    c.point((0, 0, f(0, 0)))


@figure("n2-hessian-shapes", size=(FULL, 1.9), panels=3, view=(35, 24), alt=ALT)
def hessian_shapes(a, b, c):
    for canvas, (f, _), cap in zip((a, b, c), SHAPES, ("a bowl", "a cap", "a saddle")):
        surface(canvas, f, 2.6 if canvas is a else 1.4)
        canvas.caption = cap
