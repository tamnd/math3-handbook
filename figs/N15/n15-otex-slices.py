"""N15, Chapter 12, fig:otex-slices. A domain with slices that change, and the kernel of a slice at 0.

The kernel of a disc of radius R at its center is 1/(pi R^2). The program checks the two formulas of ex:otex-slices and
that both functions have a positive Laplacian in t.
"""

import numpy as np

from mhb.figlib import figure

t = np.linspace(0, 1.6, 161)


def log_kernel(radius2):
    return -np.log(np.pi * radius2)


SOLID = log_kernel(np.exp(-t ** 2))
assert np.allclose(SOLID, t ** 2 - np.log(np.pi))
u = np.linspace(0, 0.965, 120)
BALL = log_kernel(1 - u ** 2)
assert np.all(BALL >= u ** 2 - np.log(np.pi) - 1e-12)
for x, v in ((t, SOLID), (u, BALL)):
    d = x[1] - x[0]
    lap = np.diff(v, 2) / d ** 2 + (v[2:] - v[:-2]) / (2 * d) / x[1:-1]
    assert np.all(lap > 3.9)

ALT = ("Two charts over |t|. Left: the region under the curve |z| = exp(-|t|^2/2), shaded, which starts at the height 1 "
       "and falls. Three vertical segments at |t| = 0, 0.7 and 1.4 reach from the axis to the curve, and they get shorter. "
       "Right: two curves that start at one point at the height -1.14 and go up. The dashed one goes up faster and leaves "
       "the picture before |t| = 1, the solid one goes on to 1.6.")


@figure("n15-otex-slices", size=(5.05, 2.25), panels=2, aspect="auto", share=False, alt=ALT)
def draw(a, b):
    a.view(-0.35, 3.2, -0.22, 1.4)
    far = np.linspace(0, 2.4, 121)
    a.region(np.vstack([[(0, 0)], np.column_stack([far, np.exp(-far ** 2 / 2)]), [(2.4, 0)]]), k=0.85)
    a.axes(0, 2.45, 0, 1.1, xlabel="", ylabel="", xticks=(0.7, 1.4), yticks=(1,), zero="", over=0.1)
    a.label((2.55, 0), r"\lvert t \rvert", pos="right", gap=2)
    a.label((0, 1.2), r"\lvert z \rvert", pos="above", gap=2)
    a.path(np.column_stack([far, np.exp(-far ** 2 / 2)]), color="ink", width=1.0)
    for v in (0, 0.7, 1.4):
        a.path([(v, 0), (v, np.exp(-v ** 2 / 2))], color="accent", width=2.0)
    b.view(-0.3, 2.25, -2.1, 2.3)
    b.axes(0, 1.7, -1.6, 1.7, xlabel="", ylabel="", xticks=(1,), yticks=(-1, 0, 1), zero="", over=0.12,
           origin=(0, -1.6))
    b.label((1.82, -1.6), r"\lvert t \rvert", pos="right", gap=2)
    b.path(np.column_stack([t, SOLID]), color="accent", width=1.3)
    keep = BALL < 1.6
    b.path(np.column_stack([u[keep], BALL[keep]]), color="ink", width=1.0, dash="dashed")
    a.caption, b.caption = "three slices", "the kernel at 0"
