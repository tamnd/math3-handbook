"""G5, Chapter 6, fig:shom-hurewicz. The singular 2-simplex tau(t_0, t_1, t_2) = (f . g)(t_1 / 2 + t_2).

Left: Delta^2 with e_0 = (0, 0), e_1 = (1, 0), e_2 = (1/2, sqrt 3 / 2), and the level lines t_1 / 2 + t_2 = c for
c = 1/8, ..., 7/8, on which tau is constant. Right: a schematic picture of the image, the path f from x to y, the
path g from y to z, and the edge f . g from x to z, which runs along f and then along g. The program checks that the
level lines are parallel to the segment from e_1 to the midpoint of [e_0, e_2], and that on the three edges the
parameter t_1 / 2 + t_2 is (1 + s)/2, s and s/2, so the faces are g, f . g and f.
"""

import numpy as np

from mhb.figlib import FULL, figure

E = [np.array((0.0, 0.0)), np.array((1.0, 0.0)), np.array((0.5, np.sqrt(3) / 2))]


def phi(t):
    return t[1] / 2 + t[2]


def bary(s, i, j):
    t = np.zeros(3)
    t[i], t[j] = 1 - s, s
    return t


def level(c):
    """The ends of the level line phi = c in Delta^2."""
    if c <= 0.5:
        p, q = bary(2 * c, 0, 1), bary(c, 0, 2)
    else:
        p, q = bary(2 * c - 1, 1, 2), bary(c, 0, 2)
    return [sum(t[k] * E[k] for k in range(3)) for t in (p, q)], (p, q)


d = (E[0] + E[2]) / 2 - E[1]
for c in np.arange(1, 8) / 8:
    (p, q), (tp, tq) = level(c)
    assert abs(phi(tp) - c) < 1e-12 and abs(phi(tq) - c) < 1e-12
    assert abs((q - p)[0] * d[1] - (q - p)[1] * d[0]) < 1e-12
for s in np.linspace(0, 1, 9):
    assert abs(phi(bary(s, 1, 2)) - (1 + s) / 2) < 1e-12        # d_0: (f . g)((1 + s)/2) = g(s)
    assert abs(phi(bary(s, 0, 2)) - s) < 1e-12                  # d_1: (f . g)(s)
    assert abs(phi(bary(s, 0, 1)) - s / 2) < 1e-12              # d_2: (f . g)(s/2) = f(s)

ALT = ("Two pictures. On the left a triangle with vertices e zero, e one, e two, crossed by seven parallel lines "
       "that run in the direction from e one to the middle of the opposite side. On the right three points x, y, z, "
       "a curve f from x to y, a curve g from y to z, and a curve f dot g from x to z close to them, with the thin "
       "region between them shaded.")


def bez(p, q, r, n=40):
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * p + 2 * t * (1 - t) * q + t ** 2 * r


@figure("g5-shom-hurewicz", size=(FULL * 0.8, 1.5), panels=2, alt=ALT)
def plot(a, b):
    a.region(E, color="accent", k=0.85)
    for c in np.arange(1, 8) / 8:
        (p, q), _ = level(c)
        a.segment(p, q, color="accent", width=0.6)
    a.polygon(E, width=0.8)
    for k, pos in enumerate(("below left", "below right", "above")):
        a.point(E[k], f"e_{k}", pos=pos, r=1.6, size="footnotesize")
    a.view(-0.3, 1.3, -0.2, 1.0)

    x, y, z = np.array((0.0, 0.0)), np.array((0.9, 0.75)), np.array((1.8, 0.0))
    F = bez(x, np.array((0.25, 0.55)), y)
    G = bez(y, np.array((1.55, 0.55)), z)
    H = bez(x, np.array((0.9, 0.9)), z)
    b.region(np.vstack([F, G, H[::-1]]), color="accent", k=0.8)
    b.path(F, width=0.8)
    b.path(G, width=0.8)
    b.path(H, width=0.8, dash="dashed")
    for P, nm, pos in ((F, "f", "above left"), (G, "g", "above right"), (H, r"f \cdot g", "below")):
        b.arrow(P[19], P[21], width=0.9)
        b.label(P[20], nm, pos=pos, size="footnotesize")
    for p, nm, pos in ((x, "x", "below left"), (y, "y", "above"), (z, "z", "below right")):
        b.point(p, nm, pos=pos, r=1.6, size="footnotesize")
    b.view(-0.3, 2.1, -0.2, 1.0)
