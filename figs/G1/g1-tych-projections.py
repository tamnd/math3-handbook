"""G1, Chapter 9, fig:tych-projections. The proof of Tychonoff's theorem for three factors.

The cube [0,1]^3 is drawn in an oblique view, (a, b, c) -> (a + 0.45 c, b + 0.3 c). Three sets of an ultrafilter are
drawn as nested boxes about x = (0.6, 0.4, 0.7), with half sides 0.3, 0.17 and 0.08, clipped to the cube. To the
right, the three factors X1, X2, X3 are horizontal copies of [0,1] with the projections of the boxes, nested intervals,
drawn as brackets under the line, that close in on x1, x2 and x3. The program checks that each box lies in the cube and in the one before, that each
contains x, and that the projections of the boxes are the drawn intervals, nested.
"""

from itertools import product

from mhb.figlib import FULL, figure

X = (0.6, 0.4, 0.7)
HALF = (0.3, 0.17, 0.08)
BOXES = [[(max(0.0, x - h), min(1.0, x + h)) for x in X] for h in HALF]
for k, bx in enumerate(BOXES):
    assert all(0 <= lo < x < hi <= 1 for (lo, hi), x in zip(bx, X))
    if k:
        assert all(p[0] <= q[0] and q[1] <= p[1] for p, q in zip(BOXES[k - 1], bx))
for i in range(3):
    corners = [cn[i] for bx in BOXES for cn in product(*bx)]
    assert min(corners) == BOXES[0][i][0] and max(corners) == BOXES[0][i][1]
ALT = ("At the left, a cube drawn in perspective with three nested boxes inside it, each smaller and with a thicker "
       "line, around a point x. At the right, three horizontal intervals labelled X 1, X 2 and X 3, each with three "
       "nested coloured intervals around a point x 1, x 2 or x 3. Arrows labelled p 1, p 2 and p 3 go from the cube "
       "to the intervals.")


def proj(p):
    a, b, c = p
    return (a + 0.45 * c, b + 0.3 * c)


EDGES = [(u, v) for u in product((0, 1), repeat=3) for v in product((0, 1), repeat=3)
         if sum(abs(s - t) for s, t in zip(u, v)) == 1 and u < v]
assert len(EDGES) == 12
SHADES = (0.8, 0.6, 0.35)


def corner(bx, e):
    return tuple(bx[i][e[i]] for i in range(3))


@figure("g1-tych-projections", size=(FULL * 0.9, 2.0), alt=ALT)
def projections(c):
    c.view(-0.2, 3.6, -0.25, 1.45)
    for u, v in EDGES:
        c.segment(proj(u), proj(v), color="ink", width=0.6)
    for bx, kk in zip(BOXES, SHADES):
        for u, v in EDGES:
            c.segment(proj(corner(bx, u)), proj(corner(bx, v)), color="accent", width=0.4 + 0.5 * (1 - kk))
    c.point(proj(X), r=1.2)
    c.label(proj(X), "x", pos="below left", size="scriptsize", gap=1, halo=True)
    x0 = 2.2
    for i, y in enumerate((1.15, 0.65, 0.15)):
        c.segment((x0, y), (x0 + 1.0, y), color="ink", width=0.7)
        for k, bx in enumerate(BOXES):
            lo, hi = bx[i]
            yy = y - 0.08 * (k + 1)
            c.segment((x0 + lo, yy), (x0 + hi, yy), color="accent", width=1.0)
            for t in (lo, hi):
                c.segment((x0 + t, yy), (x0 + t, yy + 0.04), color="accent", width=1.0)
        c.point((x0 + X[i], y), r=1.1)
        c.label((x0 + X[i], y), f"x_{i + 1}", pos="above", size="scriptsize", gap=3)
        c.label((x0 + 1.0, y), f"X_{i + 1}", pos="right", size="scriptsize", gap=3)
        c.arrow((1.55, 0.7 + 0.12 * (1 - i)), (x0 - 0.1, y), color="muted")
        # the arrow to X_1 rises, so p_1 goes above its shaft
        c.label((x0 - 0.1, y), f"p_{i + 1}", pos="above left" if i == 0 else "below left", size="scriptsize", gap=1)
