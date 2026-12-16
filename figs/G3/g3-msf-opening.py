"""G3, Chapter 11, fig:msf-opening.

Left: the wire frame over the boundary of the square [-1, 1]^2 with the heights x^2 - y^2, and the minimal graph that
spans it. Right: the sections of the computed graph over the two middle lines y = 0 and x = 0 of the square, against x and
against y, with the sections x^2 and -y^2 of the saddle z = x^2 - y^2 over the same lines.

The method: the program runs relax_minimal of g3kit (alg:msf-relax) on a grid of 32 x 32 squares from 0 inside until
the largest change is below 1e-10. It checks the numbers of exr:msf-relax-compute: 2209 sweeps, the largest
difference 0.1432 from x^2 - y^2 at (-0.8125, 0), the film below the saddle there, and h(0, 0) = 0. It also checks
that the residual of the minimal surface equation by central differences is small inside.
"""

import numpy as np

from g3kit import Scene
from msfkit import relax_minimal
from mhb.figlib import FULL, figure

N = 32
D = 2.0 / N
XS = [-1 + i * D for i in range(N + 1)]
H = [[XS[i] ** 2 - XS[j] ** 2 if i in (0, N) or j in (0, N) else 0.0 for j in range(N + 1)] for i in range(N + 1)]
CH = relax_minimal(H, D, 40000, tol=1e-10)
assert len(CH) == 2209
Hm = np.array(H)
X, Y = np.meshgrid(XS, XS, indexing="ij")
DIFF = Hm - (X ** 2 - Y ** 2)
k = np.unravel_index(np.argmax(np.abs(DIFF)), DIFF.shape)
assert abs(abs(DIFF[k]) - 0.1432) < 5e-5 and abs(abs(X[k]) - 0.8125) < 1e-9 and abs(Y[k]) < 1e-9
assert DIFF[k] < 0 and abs(Hm[N // 2, N // 2]) < 1e-6
p = (Hm[2:, 1:-1] - Hm[:-2, 1:-1]) / (2 * D)
q = (Hm[1:-1, 2:] - Hm[1:-1, :-2]) / (2 * D)
r = (Hm[2:, 1:-1] - 2 * Hm[1:-1, 1:-1] + Hm[:-2, 1:-1]) / D ** 2
t = (Hm[1:-1, 2:] - 2 * Hm[1:-1, 1:-1] + Hm[1:-1, :-2]) / D ** 2
s = (Hm[2:, 2:] - Hm[2:, :-2] - Hm[:-2, 2:] + Hm[:-2, :-2]) / (4 * D * D)
assert np.abs((1 + q * q) * r - 2 * p * q * s + (1 + p * p) * t).max() < 1e-6
P = np.dstack([X, Y, Hm])
SADDLE = np.dstack([X, Y, X ** 2 - Y ** 2])
FRAME = ([(x, -1) for x in XS] + [(1, y) for y in XS[1:]] + [(x, 1) for x in XS[::-1][1:]]
         + [(-1, y) for y in XS[::-1][1:]])
FRAME = [np.array([x, y, x * x - y * y]) for x, y in FRAME]
ALT = ("Two panels. Left: a wire frame that rises at two opposite sides of a square and dips at the other two, with "
       "a shaded film that spans it like a saddle. Right: a graph with two parabolas in black, one opening upward and one "
       "downward, and two coloured curves with the same end points. The upper coloured curve lies below the upward "
       "parabola and is flatter, and the lower one lies above the downward parabola.")


@figure("g3-msf-opening", size=(FULL, 2.4), panels=2, share=False, ratios=(1.2, 1), view=(-35, 25), alt=ALT)
def opening(a, b):
    sa = Scene(a)
    sa.surface(P, color="accent", edge="accent", width=0.04, k=(0.25, 0.85))
    sa.curve(FRAME, color="ink", width=1.6, bias=0.02)
    sa.draw()
    b.aspect = "auto"
    b.axes(-1.1, 1.1, -1.1, 1.1, xlabel="x,\\ y", ylabel="z", xticks=[-1, 1], yticks=[-1, 1])
    b.path([(x, x * x) for x in np.linspace(-1, 1, 81)], color="ink", width=0.7)
    b.path([(y, -y * y) for y in np.linspace(-1, 1, 81)], color="ink", width=0.7)
    b.path([(XS[i], H[i][N // 2]) for i in range(N + 1)], color="accent", width=1.2)
    b.path([(XS[j], H[N // 2][j]) for j in range(N + 1)], color="accent", width=1.2)
    b.label((-0.08, 0.5), "y = 0", pos="left", size="footnotesize")
    b.label((-0.08, -0.5), "x = 0", pos="left", size="footnotesize")
