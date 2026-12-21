"""C5, Chapter 12, fig:mcp-balls. Unit balls of three norms on the symmetric 2 by 2 matrices. (a) The diagonal
matrices diag(x, z): the nuclear ball is the square |x| + |z| <= 1, the Frobenius ball the disc and the spectral
ball the square max(|x|, |z|) <= 1, and the matrices of rank one are the two axes. (b) The matrices with trace 1/2,
[[1/4 + a, b], [b, 1/4 - a]], in the coordinates (a, b): with r^2 = a^2 + b^2 the eigenvalues are 1/4 + r and
1/4 - r, the matrices of rank one form the circle r = 1/4, and the nuclear, Frobenius and spectral balls are the
discs of radius 1/2, sqrt(7)/4 and 3/4. Inside the circle the matrix is positive semidefinite and its nuclear norm
is its trace 1/2. The program checks the radii from the singular values."""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint


def norms(a, b, t=0.5):
    s = np.linalg.svd(np.array([[t / 2 + a, b], [b, t / 2 - a]]), compute_uv=False)
    return s.sum(), math.sqrt((s ** 2).sum()), s[0], s[1]


for th in np.linspace(0, 2 * math.pi, 13):
    u, v = math.cos(th), math.sin(th)
    assert abs(norms(0.5 * u, 0.5 * v)[0] - 1) < 1e-12
    assert abs(norms(math.sqrt(7) / 4 * u, math.sqrt(7) / 4 * v)[1] - 1) < 1e-12
    assert abs(norms(0.75 * u, 0.75 * v)[2] - 1) < 1e-12
    assert norms(0.25 * u, 0.25 * v)[3] < 1e-12
    assert abs(norms(0.2 * u, 0.2 * v)[0] - 0.5) < 1e-12

ALT = ("Two panels. On the left, in the plane of the diagonal entries, a shaded square with corners on the axes, the "
       "nuclear ball, inside the unit circle, the Frobenius ball, inside a dashed square, the spectral ball. The "
       "axes, the matrices of rank one, pass through the corners of the shaded square. On the right, for trace one "
       "half, a small circle of rank one matrices inside a shaded disc of radius 1/2, the nuclear ball, inside two "
       "larger circles of radius 0.66 and 0.75, the Frobenius and spectral balls.")


def circle(r, n=181):
    return [(r * math.cos(2 * math.pi * k / (n - 1)), r * math.sin(2 * math.pi * k / (n - 1))) for k in range(n)]


@figure("c5-mcp-balls", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def balls(a, b):
    a.axes(-1.3, 1.3, -1.3, 1.3, xlabel="x", ylabel="z", xticks=[-1, 1], yticks=[-1, 1], over=0.1)
    a.polygon([(1, 0), (0, 1), (-1, 0), (0, -1)], fill=tint("accent", 0.7), color="accent", width=1.0)
    a.curve(circle(1), color="series1", width=0.8)
    a.polygon([(1, 1), (-1, 1), (-1, -1), (1, -1)], color="series2", width=0.8, dash="dashed")
    a.segment((-1.2, 0), (1.2, 0), color="ink", width=1.2)
    a.segment((0, -1.2), (0, 1.2), color="ink", width=1.2)
    for p in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        a.point(p, color="ink", r=1.5)
    a.caption = "diagonal matrices"
    b.axes(-0.85, 0.85, -0.85, 0.85, xlabel="a", ylabel="b", xticks=[-0.5, 0.5], yticks=[-0.5, 0.5], over=0.05)
    b.polygon(circle(0.5)[:-1], fill=tint("accent", 0.7), color="accent", width=1.0)
    b.polygon(circle(0.25)[:-1], fill=tint("accent", 0.4), color="ink", width=1.2)
    b.curve(circle(math.sqrt(7) / 4), color="series1", width=0.8)
    b.curve(circle(0.75), color="series2", width=0.8, dash="dashed")
    b.text((0, -0.25), "rank one", pos="below", size="scriptsize")
    b.caption = "trace $\\tfrac12$"
