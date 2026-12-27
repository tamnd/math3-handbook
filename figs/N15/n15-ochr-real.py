"""N15, Chapter 9, fig:ochr-real. The real points of x^2 = y^2 z and the ideals on the two halves of the axis."""

import numpy as np

from mhb.figlib import HALF, Camera, figure, tint

CAM = Camera(-78, 18)
S, Y = np.linspace(-1, 1, 17), np.linspace(-1, 1, 9)


def umbrella(y, s):
    p = np.array([y * s, y, s * s])
    assert np.isclose(p[0] ** 2, p[1] ** 2 * p[2])
    return p


ALT = ("A surface in space that rises from a line and crosses itself along the vertical axis. Below the surface only "
       "the axis goes on. The label (f) stands at the bottom of the surface, and the label (x, y) at the axis below it.")


@figure("n15-ochr-real", size=(HALF, 2.7), alt=ALT)
def draw(a):
    cells = [np.array([umbrella(y, s) for y, s in ((y0, s0), (y1, s0), (y1, s1), (y0, s1))])
             for y0, y1 in zip(Y, Y[1:]) for s0, s1 in zip(S, S[1:])]
    a.segment(CAM.project((0, 0, -0.95)), CAM.project((0, 0, 0)), color="accent", width=1.9)
    for q in sorted(cells, key=lambda q: CAM.depth(q.mean(axis=0))):
        a.path(CAM.project(q), closed=True, color="muted", width=0.3, fill=tint("accent", 0.75))
    a.segment(CAM.project((0, 0, 0)), CAM.project((0, 0, 1.0)), color="accent", width=1.9)
    a.point(CAM.project((0, 0, 0)), color="ink", r=2.2)
    p0 = np.asarray(CAM.project((0, 0, 0)))
    a.segment(p0, p0 + np.array([0.62, -0.3]), color="ink", width=0.6)
    a.label(p0 + np.array([0.62, -0.3]), r"\mathcal{J}_0 = (f)", pos="right", size="footnotesize", gap=2)
    a.point(CAM.project((0, 0, -0.65)), color="ink", r=2.2)
    a.label(CAM.project((0, 0, -0.65)), r"\mathcal{J}_a = (x, y)", pos="right", size="footnotesize", gap=5)
    a.arrow(CAM.project((0, 0, 1)), CAM.project((0, 0, 1.4)), color="ink", width=0.6)
    a.label(CAM.project((0, 0, 1.4)), "z", pos="above")
