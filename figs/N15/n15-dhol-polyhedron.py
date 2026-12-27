"""N15, Chapter 3, fig:dhol-polyhedron. Two plane sets given by |z^2 - 1| < c and |z| < 1.4, for c = 1.2 and c = 0.9.

The program draws the boundary in polar form and checks it, and it checks that the first set holds 0 and the second one
does not meet the line Re z = 0.
"""

import numpy as np

from mhb.figlib import WIDE, figure

RAD = 1.4


def far(c, t):
    """The largest r with |r^2 exp(2it) - 1| <= c."""
    return np.sqrt(np.cos(2 * t) + np.sqrt(np.maximum(c * c - np.sin(2 * t) ** 2, 0)))


def near(c, t):
    return np.sqrt(np.maximum(np.cos(2 * t) - np.sqrt(np.maximum(c * c - np.sin(2 * t) ** 2, 0)), 0))


def pt(r, t):
    return np.column_stack([r * np.cos(t), r * np.sin(t)])


T = np.linspace(0, 2 * np.pi, 241)
C1 = far(1.2, T)
S1 = pt(np.minimum(C1, RAD), T)
z = S1[:, 0] + 1j * S1[:, 1]
assert np.allclose(np.maximum(np.abs(z * z - 1) / 1.2, np.abs(z) / RAD), 1)
assert np.any(C1 > RAD) and np.any(C1 < RAD)
LIM = 0.5 * np.arcsin(0.9)
s = LIM * np.sin(np.linspace(-np.pi / 2, np.pi / 2, 90))
LOBE = np.vstack([pt(far(0.9, s), s), pt(near(0.9, s[::-1]), s[::-1])])
z = LOBE[:, 0] + 1j * LOBE[:, 1]
assert np.allclose(np.abs(z * z - 1), 0.9, atol=1e-6) and np.abs(z).max() < RAD and z.real.min() > 0.2
y = np.linspace(-1.4, 1.4, 99)
assert np.all(np.abs((1j * y) ** 2 - 1) >= 0.9) and abs(0 - 1) < 1.2

ALT = ("Two pictures in the plane with the points -1, 0 and 1. Left: a filled region with a narrow waist at 0. It is "
       "bounded above and below by a curve with two bulges, and on the far left and the far right by arcs of the "
       "circle with the radius 1.4. Right: two filled ovals, one around -1 and one around 1, inside the dashed "
       "circle, with 0 as a hollow dot between them.")


@figure("n15-dhol-polyhedron", size=(WIDE, 1.9), panels=2, alt=ALT)
def polyhedron(a, b):
    for c in (a, b):
        c.view(-1.6, 1.6, -1.6, 1.6)
        c.circle((0, 0), RAD, color="muted", width=0.7, dash="dashed")
    a.path(pt(C1, T), color="muted", width=0.7, dash="dashed")
    a.region(list(map(tuple, S1[:-1])), k=0.8, edge="accent", width=1.2)
    for m in (1, -1):
        b.region([(m * p, q) for p, q in LOBE], k=0.8, edge="accent", width=1.2)
    for c in (a, b):
        for x, w in ((-1, "-1"), (1, "1")):
            c.point((x, 0), w, pos="below", r=1.8, size="footnotesize")
        c.point((0, 0), "0", pos="below", r=1.8, size="footnotesize", hollow=c is b)
    a.caption, b.caption = "bound 1.2", "bound 0.9"
