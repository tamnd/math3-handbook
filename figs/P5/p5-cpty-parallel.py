"""P5, Chapter 7, fig:cpty-parallel. Two channels side by side, and a choice between two channels.

The program computes the two capacities for two noisy bits with the noise 0.1, once with the formulas of the chapter
and once from the joint matrices, where the uniform input law is best since both channels are symmetric.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

W = np.array([[0.9, 0.1], [0.1, 0.9]])
BIT = 1 + float(0.1 * np.log2(0.1) + 0.9 * np.log2(0.9))


def uniform(w):
    q = w.mean(axis=0)
    return float(np.mean(np.where(w > 0, w * np.log2(np.where(w > 0, w, 1) / q), 0).sum(axis=1)))


both = np.kron(W, W)
choice = np.block([[W, np.zeros((2, 2))], [np.zeros((2, 2)), W]])
assert np.isclose(uniform(both), 2 * BIT) and np.isclose(2 * BIT, 1.062, atol=5e-4)
assert np.isclose(uniform(choice), np.log2(2 * 2**BIT)) and np.isclose(1 + BIT, 1.531, atol=5e-4)

ALT = ("Two diagrams with a box W above a box V. Left: the input x goes into W and the input x' goes into V at the "
       "same time, and the outputs y and y' come out on the right. Right: one input arrives at a switch, which "
       "points to W. The way through V is dashed. The ways meet again in one output.")


@figure("p5-cpty-parallel", size=(FULL, 1.8), panels=2, alt=ALT)
def parallel(a, b):
    h, w, up = 0.36, 0.55, 0.62
    for c in (a, b):
        for y, name in ((up, "W"), (-up, "V")):
            dashed = c is b and y < 0
            c.polygon([(-w, y - h), (w, y - h), (w, y + h), (-w, y + h)], fill=None if dashed else tint("accent", 0.85),
                      color="muted" if dashed else "accent", width=0.8)
            c.label((0, y), name, pos="center")
    for y, x_name, y_name in ((up, "x", "y"), (-up, "x'", "y'")):
        a.arrow((-1.6, y), (-w, y), color="ink")
        a.arrow((w, y), (1.6, y), color="ink")
        a.label((-1.6, y), x_name, pos="left", gap=3)
        a.label((1.6, y), y_name, pos="right", gap=3)
    b.segment((-2.1, 0), (-1.65, 0), color="ink")
    b.point((-1.65, 0), color="ink", r=1.8)
    b.segment((-1.65, 0), (-1.2, up), color="accent", width=1.4)
    b.point((-1.2, up), color="ink", r=1.4)
    b.point((-1.2, -up), color="ink", hollow=True, r=1.4)
    b.arrow((-1.2, up), (-w, up), color="ink")
    b.arrow((-1.14, -up), (-w, -up), color="muted", dash="dashed")
    b.segment((w, up), (1.25, up), color="ink")
    b.segment((w, -up), (1.25, -up), color="muted", dash="dashed")
    b.segment((1.25, -up), (1.25, 0), color="muted", dash="dashed")
    b.segment((1.25, up), (1.25, 0), color="ink")
    b.arrow((1.25, 0), (2.1, 0), color="ink")
    b.label((-2.1, 0), "x", pos="left", gap=3)
    b.label((2.1, 0), "y", pos="right", gap=3)
    a.caption = "side by side: $C(W) + C(V)$"
    b.caption = "a choice: $\\log (2^{C(W)} + 2^{C(V)})$"
