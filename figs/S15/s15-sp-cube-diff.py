"""S15, Chapter 4, fig:sp-cube-diff.

a = 3, b = 1.2, oblique view (x right, y up, z into the page). From the cube [0, a]^3 the corner cube
[a - b, a] x [a - b, a] x [0, b] (top, front, right) is removed and drawn dashed. The rest is three boxes:
the bottom slab a by (a - b) by a, the back box a by b by (a - b), and the side box (a - b) by b by b.
"""
from mhb.figlib import HALF, figure, style

A, B = 3.0, 1.2
D = A - B
DX, DY = 0.5, 0.38
SLAB = (0, 0, 0, A, D, A)
BACK = (0, D, B, A, A, A)
SIDE = (0, D, 0, D, A, B)


def vol(t):
    return (t[3] - t[0]) * (t[4] - t[1]) * (t[5] - t[2])


assert abs(vol(SLAB) + vol(BACK) + vol(SIDE) - (A ** 3 - B ** 3)) < 1e-9
assert abs(A ** 3 - B ** 3 - D * (A * A + A * B + B * B)) < 1e-9


def o(x, y, z):
    return (x + DX * z, y + DY * z)


def box(c, t, k):
    x0, y0, z0, x1, y1, z1 = t
    c.region([o(x0, y0, z0), o(x1, y0, z0), o(x1, y1, z0), o(x0, y1, z0)], color="accent", k=k, edge="ink")
    c.region([o(x0, y1, z0), o(x1, y1, z0), o(x1, y1, z1), o(x0, y1, z1)], color="accent", k=k - 0.1, edge="ink")
    c.region([o(x1, y0, z0), o(x1, y0, z1), o(x1, y1, z1), o(x1, y1, z0)], color="accent", k=k - 0.05, edge="ink")


@figure("s15-sp-cube-diff", size=(HALF, 2.1), alt="A cube of edge a from which a small cube of edge b is missing at the top front right corner; the missing cube is drawn with dashed lines. The rest is made of a bottom slab, a box at the back of the top layer, and a box at the left front of the top layer, in three shades.")
def cube_diff(c):
    box(c, SLAB, 0.95)
    box(c, BACK, 0.8)
    box(c, SIDE, 0.88)
    x0, y0, z0 = D, D, 0
    for p, q in [((x0, y0, z0), (A, y0, z0)), ((A, y0, z0), (A, A, z0)), ((A, A, z0), (x0, A, z0)),
                 ((A, A, z0), (A, A, B)), ((A, y0, z0), (A, y0, B))]:
        c.segment(o(*p), o(*q), color="muted", dash="dashed", width=style.CTRL)
    c.label(o(A / 2, D / 2, 0), "a \\cdot a \\cdot (a-b)", pos="center", size="scriptsize")
    c.label(o(A / 2, A, (A + B) / 2), "a \\cdot b \\cdot (a-b)", pos="center", size="scriptsize")
    c.label(o(D / 2, (D + A) / 2, 0), "b \\cdot b \\cdot (a-b)", pos="center", size="scriptsize")
    c.brace((A, -0.1), (0, -0.1), "a", size="footnotesize")
    c.brace((-0.1, 0), (-0.1, D), "a - b", size="footnotesize")
    c.brace((-0.1, D), (-0.1, A), "b", size="footnotesize")
