"""G7, Chapter 2, fig:pvar-ranks. The quadrics in P^3 of rank 4, 3, 2 and 1, in one affine piece.

The four forms are x^2 + y^2 - z^2 - w^2, x^2 + y^2 - z^2, x^2 - z^2 and y^2, with w = 1 in the picture. The program
computes the ranks of their matrices, and checks that every point of the drawn lines of the first surface lies on it.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

DIAG = [(1, 1, -1, -1), (1, 1, -1, 0), (1, 0, -1, 0), (0, 1, 0, 0)]
assert [np.linalg.matrix_rank(np.diag(d)) for d in DIAG] == [4, 3, 2, 1]
H, M = 1.25, 16


def ruling(a, s):
    """The line (cos a, sin a, 0) + z (-s sin a, s cos a, 1) of the surface x^2 + y^2 - z^2 = 1, for |z| <= H."""
    return [np.array((np.cos(a) - s * z * np.sin(a), np.sin(a) + s * z * np.cos(a), z)) for z in (-H, H)]


LINES = {s: [ruling(2 * np.pi * i / M, s) for i in range(M)] for s in (1, -1)}
for s in LINES:
    for p, q in LINES[s]:
        for w in np.linspace(-1, 2, 7):
            x, y, z = p + w * (q - p)
            assert abs(x * x + y * y - z * z - 1) < 1e-9
for p, q in LINES[1]:      # two lines of one family do not meet, so their distance is positive
    for a, b in LINES[1]:
        n = np.cross(q - p, b - a)
        assert (p is a) or np.linalg.norm(n) < 1e-9 or abs(n @ (a - p)) > 1e-3

ALT = ("Four surfaces in a row. First a surface shaped like a cooling tower, made of two families of straight lines that "
       "cross each other. Second a double cone with a marked vertex. Third two planes that cross in a line. Fourth one "
       "single plane.")


def ring(cv, r, z):
    P = [(r * np.cos(a), r * np.sin(a), z) for a in np.linspace(0, 2 * np.pi, 73)]
    for p, q in zip(P, P[1:]):
        cv.segment3(p, q, color="ink", width=style.CTRL)


@figure("g7-pvar-ranks", size=(FULL, 1.95), panels=4, view=(-62, 17), alt=ALT)
def ranks(cs):
    a, b, c, d = cs
    R = np.hypot(1, H)
    for s, color, width in ((1, "accent", 0.8), (-1, "muted", 0.5)):
        for p, q in LINES[s]:
            a.segment3(p, q, color=color, width=width)
    ring(a, R, H), ring(a, R, -H)
    U = [np.array((np.cos(t), np.sin(t), 1.0)) for t in np.linspace(0, 2 * np.pi, 49)]
    for s in (H, -H):
        for i in range(48):
            b.polygon3([(0, 0, 0), s * U[i], s * U[i + 1]], fill="accent", k=0.8, opacity=0.6, edge=None)
            b.segment3(s * U[i], s * U[i + 1], color="ink", width=style.CTRL)
            if i % 4 == 0:
                b.segment3((0, 0, 0), s * U[i], color="muted", width=0.3)
    b.point((0, 0, 0), color="ink")
    for s in (1, -1):
        c.polygon3([(-H, -H, -s * H), (H, -H, s * H), (H, H, s * H), (-H, H, -s * H)], fill="accent", k=0.72,
                   opacity=0.7, edge="ink")
    c.segment3((0, -H, 0), (0, H, 0), color="accent", width=style.CURVE)
    d.polygon3([(-H, 0, -H), (H, 0, -H), (H, 0, H), (-H, 0, H)], fill="accent", k=0.55, opacity=0.9, edge="ink")
    for r, cv in zip((4, 3, 2, 1), cs):
        cv.view(-1.8, 1.8, -2.2, 1.75)
        cv.text((0, 0, -H - 0.85), f"rank {r}")
