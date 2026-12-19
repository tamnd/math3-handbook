"""N2, Chapter 8, fig:inv-ift-grid.

The inverse function theorem in a picture, for f(x, y) = (x^2 - y^2, 2xy) near a = (1, 0.5). (a) A square grid of
side 0.6 around a. (b) Its image under f, a curved grid around f(a) = (0.75, 1), drawn over the image of the same
grid under the affine map f(a) + Df(a)(x - a) (dashed), where Df(a) = [[2, -1], [1, 2]]. Near f(a) the two grids
nearly agree: on a small scale f looks like the invertible linear map Df(a), and the theorem says that f is then
invertible near a.

The method: the program checks Df(a) by finite differences, and checks that the image grid and the affine grid
differ by at most |x - a|^2 at the grid points (the second order terms of f are (s^2 - t^2, 2st)).
"""

import numpy as np

from mhb.figlib import FULL, figure

f = lambda p: np.array([p[0] ** 2 - p[1] ** 2, 2 * p[0] * p[1]])
A = np.array([1.0, 0.5])
DF = np.array([[2.0, -1.0], [1.0, 2.0]])
h = 1e-6
num = np.column_stack([(f(A + h * e) - f(A - h * e)) / (2 * h) for e in np.eye(2)])
assert np.allclose(num, DF, atol=1e-8)
aff = lambda p: f(A) + DF @ (np.asarray(p) - A)
H = 0.3
g = np.linspace(-H, H, 7)
for s in g:
    for t in g:
        p = A + np.array([s, t])
        assert np.linalg.norm(f(p) - aff(p)) <= s * s + t * t + 1e-12


def lines():
    out = []
    for s in g:
        out.append([A + np.array([s, t]) for t in np.linspace(-H, H, 31)])
        out.append([A + np.array([t, s]) for t in np.linspace(-H, H, 31)])
    return out


ALT = ("Left: a square grid of six by six cells around the point a. Right: its image, a grid of curved cells around "
       "f(a), and a dashed grid of parallelograms, the image under the linear approximation, which almost matches it "
       "near the centre and separates from it near the edges.")


@figure("n2-ift-grid", size=(FULL, 2.4), panels=2, share=False, ratios=(0.8, 1), alt=ALT)
def ift_grid(a, b):
    a.view(0.6, 1.4, 0.1, 0.9)
    for ln in lines():
        a.path(ln, color="ink", width=0.5)
    a.point(A, r"\mathbf{a}", pos="above right")
    a.caption = r"a grid near $\mathbf{a}$"
    b.view(-0.3, 1.8, 0.0, 2.0)
    b.axes(-0.3, 1.8, 0.0, 2.0, xlabel="u", ylabel="v", xticks=(1,), yticks=(1,), yticklabels=("",), zero="")
    b.label((0, 1), "1", pos="left", size="footnotesize", gap=2.6, halo=True)
    for ln in lines():
        b.path([aff(p) for p in ln], color="muted", width=0.5, dash="dashed")
        b.path([f(p) for p in ln], color="accent", width=0.6)
    b.point(f(A))
    b.label(f(A), r"\mathbf{f}(\mathbf{a})", pos="above right", gap=4, halo=True)
    b.caption = r"its image under $\mathbf{f}$ and under $D\mathbf{f}(\mathbf{a})$"
