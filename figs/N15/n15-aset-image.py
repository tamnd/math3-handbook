"""N15, Chapter 8, fig:aset-image. Real points of the images of a polydisc and of the plane under (z, w) -> (z, zw)."""

import numpy as np

from mhb.figlib import FULL, figure

Z, W = np.meshgrid(np.linspace(-0.99, 0.99, 41), np.linspace(-0.99, 0.99, 41))
assert np.all((abs(Z * W) < abs(Z)) | (Z == 0))
ALT = ("On the left, two shaded triangles, one on the right of 0 and one on the left, have dashed edges and meet in "
       "the full point 0. On the right, the whole square is shaded except the dashed vertical axis, and the point 0 "
       "on it is full.")


@figure("n15-aset-image", size=(FULL, 2.4), panels=2, alt=ALT)
def draw(a, b):
    for s in (1, -1):
        a.region([(0, 0), (s, s), (s, -s)], k=0.75)
        a.path([(0, 0), (s, s), (s, -s), (0, 0)], color="ink", width=0.8, dash="dashed")
        b.region([(0, -1.1), (s * 1.1, -1.1), (s * 1.1, 1.1), (0, 1.1)], k=0.75)
    a.axes(-1.2, 1.2, -1.1, 1.1, xlabel="x", ylabel="y", xticks=[], yticks=[], over=0.2, zero="")
    b.segment((0, -1.1), (0, 1.1), color="white", width=3.0)
    b.segment((0, -1.1), (0, 1.1), color="ink", width=0.8, dash="dashed")
    b.arrow((-1.2, 0), (1.4, 0), color="ink", width=0.6)
    b.label((1.4, 0), "x", pos="below left", gap=2)
    b.label((0, 1.1), "y", pos="above", gap=3)
    for c in (a, b):
        c.point((0, 0), color="accent", r=2.8)
    a.caption = "the image of a polydisc"
    b.caption = r"the image of $\mathbb{C}^2$"
