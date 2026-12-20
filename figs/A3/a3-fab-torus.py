"""A3, Chapter 8, fig:fab-torus. The quotient Z^2 / L for L spanned by (2, 4) and (4, 2), as Z/2 x Z/6.

The Smith form of the matrix with rows (2, 4) and (4, 2) is diag(2, 6): with Q the matrix with rows (1, -2) and (0, 1),
the map f(x, y) = (x mod 2, (y - 2x) mod 6) sends Z^2 onto Z/2 x Z/6 with kernel L. Left: the half-open parallelogram
spanned by (2, 4) and (4, 2) holds |det| = 12 points, labelled by their images under f, all different. Right: the twelve
elements of Z/2 x Z/6 on a grid that wraps around like a torus; a dashed arrow adds (0, 1) and a solid line joins x and
x + (1, 0). The program checks the kernel, the twelve points and the two images.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

U, V = (2, 4), (4, 2)
DET = U[0] * V[1] - U[1] * V[0]
assert DET == -12


def f(x, y):
    return (x % 2, (y - 2 * x) % 6)


assert f(*U) == (0, 0) and f(*V) == (0, 0)
assert f(1, 0) == (1, 4) and f(0, 1) == (0, 1)


def coords(x, y):
    return Fr(x * V[1] - y * V[0], DET), Fr(U[0] * y - U[1] * x, DET)


INSIDE = [(x, y) for x in range(0, 7) for y in range(0, 7) if all(0 <= t < 1 for t in coords(x, y))]
assert len(INSIDE) == 12
assert len({f(*p) for p in INSIDE}) == 12
for x in range(-6, 12):
    for y in range(-6, 12):
        s, t = coords(x, y)
        assert (f(x, y) == (0, 0)) == (s.denominator == 1 and t.denominator == 1)

ALT = ("Left: integer points with the rhombus spanned by (2, 4) and (4, 2) shaded; the twelve points inside it carry "
       "labels such as 0,0 and 1,4, the pairs (x mod 2, (y - 2x) mod 6), and no label repeats. Right: a grid of two rows "
       "and six columns of the pairs (a, b), with a in Z/2 and b in Z/6; dashed arrows run along the rows and wrap "
       "around at the end, and solid lines join the two rows.")


@figure("a3-fab-torus", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def torus(left, right):
    left.region([(0, 0), U, (6, 6), V], color="series1", k=0.85, edge="series1", width=0.6)
    for x in range(0, 7):
        for y in range(0, 7):
            left.point((x, y), r=0.9, color="muted")
    for p in INSIDE:
        left.point(p, r=1.6, color="series1")
        a, b = f(*p)
        side = {(0, 0): "below right", (1, 2): "left"}.get(tuple(p), "above")     # off the edge of the region
        left.label(p, f"{a},{b}", pos=side, size="tiny", gap=1.0)
    left.caption = r"12 points of $\mathbb{Z}^2$, one in each coset of $L$"
    for a in range(2):
        for b in range(6):
            p = (b, -1.3 * a)
            left_end = b == 5
            right.path([(p[0] + 0.2, p[1]), (p[0] + (0.55 if left_end else 0.8), p[1])], color="series2", width=0.7,
                       dash="dashed", arrow="->")
            if a == 0:
                right.segment((p[0], p[1] - 0.25), (p[0], p[1] - 1.05), color="series1", width=0.7)
            right.point(p, r=1.6)
            right.label(p, f"({a},{b})", pos="above left" if a == 0 else "below left", size="scriptsize", gap=1.4)
    right.caption = r"$\mathbb{Z}/2 \times \mathbb{Z}/6$; arrows add $(0,1)$, lines add $(1,0)$"
