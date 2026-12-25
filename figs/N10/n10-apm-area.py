"""N10, Chapter 12, fig:apm-area. A disc and its images under the standard map at K = 0.97, on the plane (the lift).

(a) The disc of radius 0.4 about (pi - 1, 0), near the elliptic fixed point (pi, 0), and its images under T, ...,
T^5: it turns about (pi, 0) and shears. (b) The disc of radius 0.3 about (0.5, 0.2), near the hyperbolic fixed
point (0, 0), and its images under T, T^2 and T^3: it stretches along the unstable direction and thins across it.
The boundary circle starts with 400 points; a midpoint is added (and mapped) wherever the images of two neighbours
are more than 0.01 apart (apmkit.refine). The program checks that every image has the area of the disc to 3 digits
(shoelace formula), and that in (b) the third image is more than 3 times as long as the disc is wide.
"""

import math

import numpy as np

from apmkit import refine, shoelace, standard_lift

from mhb.figlib import FILL, FULL, figure, style, tint
from n10tick import halo_ticks

K = 0.97


def images(c0, rad, n):
    circle = [(c0[0] + rad * math.cos(t), c0[1] + rad * math.sin(t))
              for t in np.linspace(0, 2 * math.pi, 400, endpoint=False)]
    out = [np.array(circle)]
    for k in range(1, n + 1):
        def f(p, k=k):
            x, y = p
            for _ in range(k):
                x, y = standard_lift(K, x, y)
            return np.array([x, y])
        _, img = refine(circle, f, 0.01)
        out.append(np.array(img))
    return out


A = images((math.pi - 1.0, 0.0), 0.4, 5)
B = images((0.5, 0.2), 0.3, 3)
for imgs, rad in ((A, 0.4), (B, 0.3)):
    for P in imgs:
        assert abs(shoelace(P) / (math.pi * rad ** 2) - 1) < 1e-3
span = np.max(np.linalg.norm(B[3][:, None, :] - B[3][None, ::7, :], axis=2))
assert span > 3 * 0.6
assert B[3][:, 0].max() < 5.4 and B[3][:, 1].max() < 2.3  # the needle stays inside the axes of (b)

ALT = ("Two panels of the (theta, r) plane. (a) A disc left of the point (pi, 0) and five images that turn clockwise "
       "about it, round to below it, drawn out by different amounts, the last almost round again, all with the same "
       "area. (b) A small disc near the origin and three images that stretch along a rising curve into a long thin "
       "needle, again of the same area.")


def draw(c, imgs, fixed, beside=False):
    """The disc and its images. beside=True puts the names of the images below them, not on them."""
    for k, P in enumerate(imgs):
        c.path([tuple(p) for p in P], color="accent" if k else "ink", closed=True, width=style.VECTOR,
               fill="accent!12" if k else tint("ink", 0.92), layer=FILL)
        m = P.mean(axis=0)
        c.label(tuple(m), "D" if k == 0 else "TD" if k == 1 else f"T^{k}D", size="footnotesize",
                pos="below right" if beside and k else "center", gap=5 if beside and k else 2.2)
    c.point(fixed, r=1.6)


@figure("n10-apm-area", size=(FULL, 2.3), panels=2, share=False, aspect="equal", alt=ALT)
def area(a, b):
    a.view(0.6, 5.9, -2.1, 2.0)
    a.axes(0.9, 5.5, -1.9, 1.8, xticks=[1, 2, 3, 4, 5], yticks=[-1, 0, 1], xlabel=r"\theta", ylabel="r",
           origin=(0.9, -1.9), zero="", over=0.15)
    draw(a, A, (math.pi, 0))
    a.label((math.pi, 0), r"(\pi, 0)", pos="below", size="footnotesize")
    b.view(-0.3, 5.8, -0.4, 2.6)
    b.axes(-0.2, 5.5, -0.2, 2.4, xticks=[1, 2, 3, 4, 5], yticks=[1, 2], xlabel=r"\theta", ylabel="r", zero="",
           over=0.15)
    draw(b, B, (0, 0), beside=True)
    halo_ticks(a, b)
