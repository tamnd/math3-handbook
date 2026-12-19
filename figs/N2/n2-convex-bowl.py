"""N2, Chapter 7, fig:ext-convex-bowl.

The convex function f(x, y) = x^2/2 + xy/4 + y^2 over the square |x|, |y| <= 1. Panel (a) shows its graph with the
chord between the points of the graph over P = (-0.9, -0.5) and Q = (0.8, 0.7), and the curve of the graph over the
segment from P to Q. Panel (b) shows the restriction phi(t) = f(P + t(Q - P)) on [0, 1], a convex function of one
variable, below its chord.

The method: the program checks that the Hessian matrix [[1, 1/4], [1/4, 2]] is positive definite, that phi is a
quadratic with phi'' = (Q - P)^T H (Q - P) > 0, and that phi lies below the chord at 101 points.
"""

import numpy as np

from _surf import Mesh, over_graph
from mhb.figlib import FULL, figure

f = lambda x, y: x * x / 2 + x * y / 4 + y * y
H = np.array([[1, 0.25], [0.25, 2]])
assert np.all(np.linalg.eigvalsh(H) > 0)
P, Q = np.array([-0.9, -0.5]), np.array([0.8, 0.7])
D = Q - P
phi = lambda t: f(*(P + t * D))
chord = lambda t: (1 - t) * phi(0) + t * phi(1)
d = 1e-4
assert abs((phi(0.5 + d) - 2 * phi(0.5) + phi(0.5 - d)) / d ** 2 - D @ H @ D) < 1e-5
ts = np.linspace(0, 1, 101)
assert all(phi(t) <= chord(t) + 1e-12 for t in ts)

ALT = ("Left: a bowl-shaped surface over a square, with a straight chord between two points of the surface; the "
       "chord runs above the surface, and a curve on the surface runs below it between the same two points. Right: "
       "the graph of a parabola on the interval from 0 to 1, below the straight segment that joins its end points.")

N = 12


@figure("n2-convex-bowl", size=(FULL, 2.3), panels=2, view=(-30, 22), share=False, alt=ALT)
def convex_bowl(a, b):
    mesh = Mesh(a)
    mesh.axes((1.5, 1.5, 1.9))
    g = np.linspace(-1, 1, N + 1)
    for i in range(N):
        for j in range(N):
            quad = [(g[i], g[j]), (g[i + 1], g[j]), (g[i + 1], g[j + 1]), (g[i], g[j + 1])]
            mesh.cell([(x, y, f(x, y)) for x, y in quad], fill="accent", k=0.35, opacity=0.8, width=0.3)
    seen = over_graph(f, a.camera.eye)
    mesh.seen_curve([(*(P + t * D), phi(t) + 0.03) for t in ts[::4]], seen, bias=0.1, color="ink",
                    width=1.0)
    mesh.seen_curve([(*(P + t * D), chord(t)) for t in ts[::4]], seen, bias=0.1, color="accent",
                    width=1.2)
    mesh.draw()
    a.point((*P, phi(0)))
    a.point((*Q, phi(1)))
    a.caption = "a chord above the graph"
    b.camera = None
    b.axes(0, 1.15, 0, 1.15, xlabel="t", ylabel="", xticks=(1,), yticks=(1,))
    b.function(phi, 0, 1, color="ink", width=1.0)
    b.segment((0, phi(0)), (1, phi(1)), color="accent", width=1.2)
    b.points([(0, phi(0)), (1, phi(1))])
    b.label((0.2, phi(0.2)), "\\varphi", pos="left")
    b.caption = "the restriction to the segment"
