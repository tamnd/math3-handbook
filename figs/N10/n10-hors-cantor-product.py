"""N10, Chapter 9, fig:hors-cantor-product. The invariant set of the linear horseshoe is the product C x C of two
Cantor sets (prop:hors-product-cantor). Drawn are the 256 squares of C_4 x C_4, the fourth stage, with the stage C_4
on both axes, the two fixed points, the orbit of period 2 and the two orbits of period 3.

The periodic points come from the itineraries, as in prop:hors-periodic. The program checks that they are
(0, 0), (3/4, 3/4), (3/10, 9/10), (9/10, 3/10) and (3/28, 27/28), (3/13, 9/13) with their images, that f maps each
orbit onto itself, and that each point lies in one of the 256 squares.
"""

from n10hors import hmap, periodic_point, tent_interval, words

from mhb.figlib import WIDE, figure, style

STAGE = sorted(tent_interval(w) for w in words(4))
assert len(STAGE) == 16 and all(abs(b - a - 1 / 81) < 1e-12 for a, b in STAGE)

ORBITS = []
for w in ([0], [1], [0, 1], [0, 0, 1], [0, 1, 1]):
    pts = [periodic_point(w[k:] + w[:k]) for k in range(len(w))]
    for k, p in enumerate(pts):
        q = hmap(p)
        r = pts[(k + 1) % len(pts)]
        assert abs(q[0] - r[0]) < 1e-12 and abs(q[1] - r[1]) < 1e-12
        assert any(a - 1e-12 <= p[0] <= b + 1e-12 for a, b in STAGE)
        assert any(a - 1e-12 <= p[1] <= b + 1e-12 for a, b in STAGE)
    ORBITS.append(pts)
for p, q in ((ORBITS[1][0], (0.75, 0.75)), (ORBITS[2][0], (0.3, 0.9)), (ORBITS[3][0], (3 / 28, 27 / 28)),
             (ORBITS[4][0], (3 / 13, 9 / 13))):
    assert abs(p[0] - q[0]) < 1e-12 and abs(p[1] - q[1]) < 1e-12

ALT = ("A square containing 256 tiny shaded squares arranged in a pattern that repeats itself at smaller scales: "
       "four groups at the corners, each made of four smaller groups, and so on. Along the bottom and the left edge, "
       "sixteen short bars mark the fourth stage of the Cantor set. Dots mark the corner (0, 0) and the point (3/4, "
       "3/4), a pair of points (0.3, 0.9) and (0.9, 0.3), and six hollow dots of two orbits of period 3.")


@figure("n10-hors-cantor-product", size=(WIDE, 2.8), alt=ALT)
def cantor_product(c):
    c.view(-0.12, 1.08, -0.12, 1.06)
    c.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=style.CONSTR, closed=True)
    for a, b in STAGE:
        for p, q in STAGE:
            c.region([(a, p), (b, p), (b, q), (a, q)], k=0.35)
        c.path([(a, -0.05), (b, -0.05)], color="accent", width=2.0)
        c.path([(-0.05, a), (-0.05, b)], color="accent", width=2.0)
    c.label((0.5, -0.07), "C", pos="below", size="footnotesize")
    c.label((-0.07, 0.5), "C", pos="left", size="footnotesize")
    for k, pts in enumerate(ORBITS):
        for p in pts:
            c.point(p, r=1.6 if k < 3 else 1.4, hollow=k >= 3)
    c.label(ORBITS[0][0], "(0, 0)", pos="above right", size="scriptsize", halo=True)
    c.label(ORBITS[1][0], "(0.75, 0.75)", pos="below left", size="scriptsize", halo=True)
    c.label(ORBITS[2][0], "(0.3, 0.9)", pos="below right", size="scriptsize", halo=True)
    c.label(ORBITS[2][1], "(0.9, 0.3)", pos="above left", size="scriptsize", halo=True)
