"""N15, Chapter 8, fig:aset-germs. Real points of (w^2 - z^3)(z - 1) = 0 and three small discs, also enlarged."""

import numpy as np

from mhb.figlib import FULL, figure

R = 0.12
CENTERS = [(0, 0), (1, 1), (0.25, 0.125)]


def on_curve(p):
    return np.isclose((p[1] ** 2 - p[0] ** 3) * (p[0] - 1), 0)


assert all(on_curve(p) for p in CENTERS)
T = np.linspace(-1.13, 1.13, 6001)
CURVE = np.column_stack([T**2, T**3])
LINE = np.column_stack([np.ones(6001), np.linspace(-1.3, 1.3, 6001)])


def piece(pts, center):
    """The part of the points in the disc, moved to 0 and enlarged to the disc of radius 1. It is one arc."""
    q = (pts - np.array(center)) / R
    keep = np.flatnonzero(np.hypot(q[:, 0], q[:, 1]) <= 1)
    if len(keep) == 0:
        return None
    assert keep[-1] - keep[0] == len(keep) - 1
    q = q[keep]
    return np.vstack([q[:: max(1, len(q) // 60)], q[-1:]])


ALT = ("On the left, a cusp with its corner at 0 opens to the right, and a vertical line at z = 1 crosses its two "
       "branches. Small circles lie around 0, around the upper crossing point and around a point between them. On the "
       "right, the three circles are enlarged: a corner, two lines that cross, and one line.")


@figure("n15-aset-germs", size=(FULL, 2.3), panels=2, share=False, ratios=(1.0, 1.7), alt=ALT)
def draw(a, b):
    a.axes(-0.4, 1.35, -1.35, 1.35, xlabel="z", ylabel="w", xticks=[], yticks=[], over=0.2, zero="")
    a.curve(CURVE[::60], width=1.2)
    a.segment((1, -1.3), (1, 1.3), color="accent", width=1.2)
    for p in CENTERS:
        a.circle(p, R, color="ink", width=0.7)
    a.label((1, 0), "1", pos="below right", size="footnotesize", gap=2)
    names = ["(0, 0)", "(1, 1)", r"(\frac14, \frac18)"]
    for k, p in enumerate(CENTERS):
        at = np.array([2.5 * k, 0])
        b.circle(at, 1, color="ink", width=0.7)
        for pts in (CURVE, LINE):
            q = piece(pts, p)
            if q is not None:
                b.curve(q + at, width=1.4)
        b.point(at, color="ink", r=1.6)
        b.label(at + (0, -1), names[k], pos="below", gap=4)
    a.caption = "the set"
    b.caption = "three germs"
