"""N16, Chapter 1, fig:mps-cat. The image of the unit square under the matrix (2 1; 1 1), and the pieces put back.

The parallelogram is cut by the lines of the integer grid with exact fractions. The program asserts that there are
four pieces, that their areas add to 1, and that the pieces modulo 1 cover each test point of the square once.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

PAR = [(Fr(0), Fr(0)), (Fr(2), Fr(1)), (Fr(3), Fr(2)), (Fr(1), Fr(1))]


def clip(poly, k, c, sign):
    """The part of the polygon with sign * (p[k] - c) >= 0."""
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        dp, dq = sign * (p[k] - c), sign * (q[k] - c)
        if dp >= 0:
            out.append(p)
        if dp * dq < 0:
            t = dp / (dp - dq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def area(poly):
    return abs(sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(poly, poly[1:] + poly[:1]))) / 2 if poly else Fr(0)


def inside(poly, x, y):
    s = [(q[0] - p[0]) * (y - p[1]) - (q[1] - p[1]) * (x - p[0]) for p, q in zip(poly, poly[1:] + poly[:1])]
    return all(v > 0 for v in s) or all(v < 0 for v in s)


PIECES = {}
for i in range(3):
    for j in range(2):
        q = PAR
        for k, c in ((0, i), (1, j)):
            q = clip(clip(q, k, c, 1), k, c + 1, -1)
        if area(q) > 0:
            PIECES[i, j] = q
assert len(PIECES) == 4 and sum(area(q) for q in PIECES.values()) == 1
BACK = {k: [(x - k[0], y - k[1]) for x, y in q] for k, q in PIECES.items()}
for u in range(1, 40):
    for v in range(1, 40):
        x, y = Fr(u, 41) + Fr(1, 9973), Fr(v, 43) + Fr(1, 9967)
        assert sum(inside(q, x, y) for q in BACK.values()) == 1

LOOK = dict(zip(sorted(PIECES), (("accent", 0.25), ("light", 0.2), ("muted", 0.35), ("accent", 0.72))))
ALT = ("Left, a long parallelogram from (0, 0) to (3, 2) over the integer grid, cut into four triangles with four "
       "shades and the numbers 1 to 4. Right, the four pieces moved into the unit square, which they fill.")


@figure("n16-mps-cat", size=(FULL * 0.95, 2.3), panels=2, share=True, ratios=(3.6, 1.6), alt=ALT)
def cat(left, right):
    for c, polys in ((left, PIECES), (right, BACK)):
        for n, key in enumerate(sorted(polys), 1):
            q = [(float(x), float(y)) for x, y in polys[key]]
            col, k = LOOK[key]
            c.region(q, color=col, k=k, edge="ink", width=0.7)
            m = (sum(x for x, _ in q) / len(q), sum(y for _, y in q) / len(q))
            c.label(m, str(n), pos="center", size="footnotesize")
    left.grid(0, 3, 0, 2, 1.0)
    for x in range(4):
        left.label((x, 0), str(x), pos="below", size="scriptsize")
    for y in (1, 2):
        left.label((0, y), str(y), pos="left", size="scriptsize")
    for x in (0, 1):
        right.label((x, 0), str(x), pos="below", size="scriptsize")
    right.label((0, 1), "1", pos="left", size="scriptsize")
    right.label((0.5, 1.06), r"\mathrm{mod}\ 1", pos="above", size="scriptsize")
