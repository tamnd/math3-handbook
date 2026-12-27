"""N15, Chapter 8, fig:aset-projection. Lines through a point q meet a conic V in two points each."""

import numpy as np

from mhb.figlib import FULL, figure

Q = np.array([-3.4, 0.0])
A, B = 1.7, 1.0
SCREEN = 3.0
SLOPES = (-0.2, 0.05, 0.24)


def meet(m):
    """The points of x^2/A^2 + y^2/B^2 = 1 on the line through Q with the slope m."""
    x = np.roots([1 / A**2 + m * m / B**2, -2 * m * m * Q[0] / B**2, (m * Q[0]) ** 2 / B**2 - 1])
    assert np.isrealobj(x) and abs(x[0] - x[1]) > 0.5
    pts = np.column_stack([x, m * (x - Q[0])])
    assert np.allclose(pts[:, 0] ** 2 / A**2 + pts[:, 1] ** 2 / B**2, 1)
    return pts


ALT = ("On the left is a point q, in the middle an oval V, and on the right a vertical line. Three lines go from q "
       "through the oval to the vertical line. Each of them meets the oval in two points and the vertical line in one.")


@figure("n15-aset-projection", size=(0.9 * FULL, 2.0), alt=ALT)
def draw(c):
    w = 2 * np.pi * np.arange(120) / 120
    c.polygon(np.column_stack([A * np.cos(w), B * np.sin(w)]), color="accent", width=1.4)
    c.segment((SCREEN, -1.6), (SCREEN, 1.8), color="ink", width=1.0)
    for m in SLOPES:
        end = (SCREEN, m * (SCREEN - Q[0]))
        c.segment(Q, end, color="ink", width=0.6)
        for p in meet(m):
            c.point(p, color="accent", r=2.0)
        c.point(end, color="ink", r=1.8, hollow=True)
    c.point(Q, color="ink", r=2.4)
    c.label(Q, "q", pos="left", gap=5)
    c.label((0, B), "V", pos="above", color="accent", gap=4)
    c.label((SCREEN, -1.6), r"\mathbb{P}^1", pos="right", gap=4)
