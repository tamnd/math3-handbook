"""N3, Chapter 11, fig:bder-opening.

The map f(x, y) = (x^2 - y^2, 2xy), the complex square z -> z^2, near a = (1, 0.5). (a) The square of side 0.5 about
a, with a grid. (b) Its image under f, a curved quadrilateral, and the parallelogram f(a) + Df(a)(square - a), dashed,
where Df(a) is the matrix [[2, -1], [1, 2]]. The two shapes differ by the remainder f(a + h) - f(a) - Df(a) h =
(h1^2 - h2^2, 2 h1 h2), of size |h|^2.

The method: the program maps a grid of the square by f and by the affine map, and checks the size of the remainder
at the corners, |h|^2 = 0.125.
"""

from mhb.figlib import FULL, figure

A = (1.0, 0.5)
R = 0.25


def f(p):
    x, y = p
    return (x * x - y * y, 2 * x * y)


def lin(p):
    h1, h2 = p[0] - A[0], p[1] - A[1]
    fa = f(A)
    return (fa[0] + 2 * h1 - h2, fa[1] + h1 + 2 * h2)


def side(p, q, n=40):
    return [(p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n) for i in range(n + 1)]


C = [(A[0] - R, A[1] - R), (A[0] + R, A[1] - R), (A[0] + R, A[1] + R), (A[0] - R, A[1] + R)]
BORDER = sum((side(C[i], C[(i + 1) % 4]) for i in range(4)), [])
GRID = [side((A[0] - R + k * R / 2, A[1] - R), (A[0] - R + k * R / 2, A[1] + R)) for k in range(1, 4)]
GRID += [side((A[0] - R, A[1] - R + k * R / 2), (A[0] + R, A[1] - R + k * R / 2)) for k in range(1, 4)]
for c in C:
    fc, lc = f(c), lin(c)
    assert abs(((fc[0] - lc[0]) ** 2 + (fc[1] - lc[1]) ** 2) ** 0.5 - 0.125) < 1e-12
ALT = ("Two panels. Left: a small square with a grid around the point a = (1, 0.5). Right: the image of the square "
       "under the map z to z squared, a curved four-sided shape around f(a) = (0.75, 1), with a dashed "
       "parallelogram, the image under the derivative, that almost covers it.")


@figure("n3-bder-opening", size=(FULL * 0.8, 2.1), panels=2, share=False, alt=ALT)
def opening(a, b):
    a.view(0.45, 1.55, 0.0, 1.05)
    for g in GRID:
        a.path(g, color="muted", width=0.35)
    a.path(BORDER, color="accent", width=1.0, closed=True)
    a.point(A, r"a", pos="below right")
    a.caption = r"a square about $a$"
    b.view(-0.15, 1.75, 0.0, 1.95)
    for g in GRID:
        b.path([f(p) for p in g], color="muted", width=0.35)
    b.path([f(p) for p in BORDER], color="accent", width=1.0, closed=True)
    b.path([lin(p) for p in BORDER], color="ink", width=0.6, dash="dashed", closed=True)
    b.point(f(A))
    b.label(f(A), r"f(a)", pos="below right", halo=True)
    b.caption = r"its image and $f(a) + Df(a)h$"
