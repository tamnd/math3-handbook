"""N2, Chapter 8, fig:inv-local-inverse.

The map f(x, y) = (x^2 - y^2, 2xy), which squares the complex number x + iy. (a) A small square V around
a = (1, 0.5), and the opposite square -V around -a, with a few grid lines in each. (b) Their common image: f maps V
onto a curved quadrilateral W around f(a) = (0.75, 1), one to one, and maps -V onto the same W, because
f(-x, -y) = f(x, y). So f has a local inverse near a, but no inverse on the whole plane.

The method: the program checks that det Df = 4(x^2 + y^2) is positive on V, that f is one to one on a fine grid of V
(the images of distinct grid points are distinct), and that f(-p) = f(p) for the grid points p.
"""

import numpy as np

from mhb.figlib import FULL, figure

f = lambda p: np.array([p[0] ** 2 - p[1] ** 2, 2 * p[0] * p[1]])
A = np.array([1.0, 0.5])
H = 0.3
g = np.linspace(-H, H, 7)
grid = [A + np.array([s, t]) for s in g for t in g]
assert all(4 * (p @ p) > 0 for p in grid)
imgs = [tuple(np.round(f(p), 9)) for p in grid]
assert len(set(imgs)) == len(imgs)
assert all(np.allclose(f(-p), f(p)) for p in grid)
assert np.allclose(f(A), (0.75, 1.0))


def side(p, q, n=30):
    return [p + (q - p) * t for t in np.linspace(0, 1, n)]


def square(c):
    corners = [c + np.array(v) for v in ((-H, -H), (H, -H), (H, H), (-H, H))]
    pts = []
    for p, q in zip(corners, corners[1:] + corners[:1]):
        pts += side(p, q)
    return pts


def lines(c):
    out = []
    for s in g[1:-1]:
        out.append(side(c + np.array([s, -H]), c + np.array([s, H])))
        out.append(side(c + np.array([-H, s]), c + np.array([H, s])))
    return out


ALT = ("Left: two small squares in the plane, one around the point (1, 0.5) and one around the opposite point "
       "(-1, -0.5), each with a grid. Right: one curved four-sided region around the point (0.75, 1) with a curved "
       "grid; both squares map onto it.")


@figure("n2-local-inverse", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def local_inverse(a, b):
    a.view(-1.8, 1.8, -1.1, 1.1)
    a.axes(-1.8, 1.8, -1.1, 1.1, xticks=(-1, 1), yticks=(-1, 1), xticklabels=("", "1"))
    a.label((-1, 0), "-1", pos="above", size="footnotesize", gap=2.6)
    for c, col in ((A, "accent"), (-A, "ink")):
        a.region(square(c), color=col, k=0.8, edge=col)
        for ln in lines(c):
            a.path(ln, color=col, width=0.4)
    a.point(A)
    a.point(-A)
    a.label(A + np.array([H, 0]), r"\mathbf{a}", pos="right", color="accent")
    a.label(-A + np.array([-H, 0]), r"-\mathbf{a}", pos="left")
    a.label(A + np.array([0, H]), "V", pos="above", color="accent")
    a.label(-A + np.array([0, -H]), "-V", pos="below")
    a.caption = r"$V$ and $-V$"
    b.view(-0.3, 1.9, -0.1, 2.2)
    b.axes(-0.3, 1.9, -0.1, 2.2, xlabel="u", ylabel="v", xticks=(1,), yticks=(1,), yticklabels=("",))
    b.label((0, 1), "1", pos="below left", size="footnotesize", gap=2.6)
    b.region([f(p) for p in square(A)], color="accent", k=0.8, edge="accent")
    for ln in lines(A):
        b.path([f(p) for p in ln], color="accent", width=0.4)
    b.point(f(A))
    b.label(f(A), r"\mathbf{f}(\mathbf{a})", pos="below right", gap=4, halo=True)
    b.label(f(A + np.array([-H, H])), "W", pos="above left", color="accent")
    b.caption = r"$\mathbf{f}(V) = \mathbf{f}(-V) = W$"
