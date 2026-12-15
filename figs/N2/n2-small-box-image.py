"""N2, Chapter 11, fig:cov-small-box-image.

The map Phi(u, v) = (u^2 - v^2, 2uv). (a) The square C = [1, 1.4] x [0.4, 0.8] with centre c = (1.2, 0.6), cut into
16 small squares. (b) The image Phi(C), bounded by four arcs of parabolas, with the images of the small squares, and
the dashed parallelogram Phi(c) + J(c)(C - c) of the affine approximation at c.

The method: the program computes det J(c) = 4(u^2 + v^2) = 7.2 and the area 7.2 * 0.16 = 1.152 of the parallelogram,
and the area of Phi(C) as the shoelace area of its boundary with many points, which must be the integral of
|det J| over C, 1.16907; it also checks that the boundary curves are arcs of parabolas.
"""

import numpy as np

from mhb.figlib import FULL, figure

U0, U1, V0, V1 = 1.0, 1.4, 0.4, 0.8
C = np.array([1.2, 0.6])


def phi(u, v):
    return (u * u - v * v, 2 * u * v)


def jac(u, v):
    return np.array([[2 * u, -2 * v], [2 * v, 2 * u]])


def shoelace(pts):
    p = np.asarray(pts, float)
    return 0.5 * abs(np.dot(p[:, 0], np.roll(p[:, 1], -1)) - np.dot(p[:, 1], np.roll(p[:, 0], -1)))


def boundary(n=400):
    t = np.linspace(0, 1, n, endpoint=False)
    s = ([(U0 + (U1 - U0) * x, V0) for x in t] + [(U1, V0 + (V1 - V0) * x) for x in t]
         + [(U1 - (U1 - U0) * x, V1) for x in t] + [(U0, V1 - (V1 - V0) * x) for x in t])
    return [phi(*p) for p in s]


J = jac(*C)
PC = np.array(phi(*C))
PAR = [tuple(PC + J @ np.array(d)) for d in ((-0.2, -0.2), (0.2, -0.2), (0.2, 0.2), (-0.2, 0.2))]
assert abs(np.linalg.det(J) - 7.2) < 1e-12
assert abs(shoelace(PAR) - 1.152) < 1e-12
exact = 4 * ((U1 ** 3 - U0 ** 3) / 3 * (V1 - V0) + (U1 - U0) * (V1 ** 3 - V0 ** 3) / 3)
assert abs(exact - 1.16907) < 1e-5 and abs(shoelace(boundary()) - exact) < 1e-5
x, y = phi(1.0, 0.5)  # the image of u = 1 lies on the parabola x = 1 - y^2/4
assert abs(x - (1 - y * y / 4)) < 1e-12
G = np.linspace(0, 1, 5)
ALT = ("Two panels. Left: a small square in the u, v plane, with corners (1, 0.4) and (1.4, 0.8), divided into 16 "
       "small squares, with its centre c marked. Right: its image in the x, y plane, a curved four-sided region "
       "bounded by arcs of parabolas and divided into 16 curved cells, with the image of c marked. A dashed "
       "parallelogram, the image under the derivative at c, lies almost on top of the curved region.")


@figure("n2-small-box-image", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.5), alt=ALT)
def small_box(a, b):
    a.axes(0.9, 1.5, 0.3, 0.9, xlabel="u", ylabel="v", origin=(0.9, 0.3), xticks=(1, 1.4), yticks=(0.4, 0.8),
           zero="", over=0.06)
    a.region([(U0, V0), (U1, V0), (U1, V1), (U0, V1)], k=0.8)
    for t in G:
        a.segment((U0 + 0.4 * t, V0), (U0 + 0.4 * t, V1), color="accent", width=0.5)
        a.segment((U0, V0 + 0.4 * t), (U1, V0 + 0.4 * t), color="accent", width=0.5)
    a.point(tuple(C), r"\mathbf{c}", pos="above right")
    a.caption = "the square $C$"
    b.axes(0, 2.0, 0, 2.4, xticks=(1, 2), yticks=(1, 2), over=0.15)
    b.region(boundary(60), k=0.8)
    s = np.linspace(0, 1, 30)
    for t in G:
        u = U0 + 0.4 * t
        b.curve([phi(u, V0 + 0.4 * w) for w in s], color="accent", width=0.5)
        v = V0 + 0.4 * t
        b.curve([phi(U0 + 0.4 * w, v) for w in s], color="accent", width=0.5)
    b.path(PAR, color="ink", width=0.7, dash="dashed", closed=True)
    b.point(tuple(PC))
    b.label(tuple(PC), r"\boldsymbol{\Phi}(\mathbf{c})", pos="right", size="small", halo=True)
    b.caption = r"the image $\boldsymbol{\Phi}(C)$"
