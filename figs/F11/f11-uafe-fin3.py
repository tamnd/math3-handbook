"""F11, Chapter 4, fig:uafe-fin3. The six loops of the universe U_0 at Fin(3), one for each permutation.

The universe is a shaded oval with the point Fin(3) in its middle. Six loops in the shape of petals start and end
at the point, one for each permutation sigma of {0, 1, 2}, labelled (sigma(0), sigma(1), sigma(2)). The loop of the
identity is muted, the three loops of transpositions are in one color and the two loops of 3-cycles in another. The
program checks that there are six permutations, that the loops are closed at the point and do not leave the oval,
and the two composites of the text: first the cycle and then the transposition, and the other way round.
"""

import numpy as np

from f11uafe import mid_arrow, perms, petal, then, winding
from mhb.figlib import figure

W, H = 4.4, 3.2
P = np.array([2.2, 1.55])
PERMS = perms(3)
assert len(PERMS) == 6
SIGMA, TAU = (1, 2, 0), (1, 0, 2)
assert then(SIGMA, TAU) == (0, 2, 1) and then(TAU, SIGMA) == (2, 1, 0)


def fixed(p):
    """The number of fixed points of the permutation p."""
    return sum(1 for i, v in enumerate(p) if i == v)


KIND = {p: {3: "muted", 1: "series1", 0: "series2"}[fixed(p)] for p in PERMS}
assert sorted(KIND.values()).count("series1") == 3 and sorted(KIND.values()).count("series2") == 2
ORDER = sorted(PERMS, key=lambda p: (-fixed(p), p))
ANGLE = {p: 60 + 48 * k for k, p in enumerate(ORDER)}
LOOPS = {p: petal(P, ANGLE[p], 1.0, 18) for p in PERMS}
for p, pts in LOOPS.items():
    assert np.allclose(pts[0], P) and np.allclose(pts[-1], P)
    inner = P + 0.5 * np.array([np.cos(np.radians(ANGLE[p])), np.sin(np.radians(ANGLE[p]))])
    assert abs(winding(pts[:-1], inner)) == 1
T = np.linspace(0, 2 * np.pi, 120, endpoint=False)
OVAL = np.stack([P[0] + 1.95 * np.cos(T), P[1] + 1.45 * np.sin(T)], axis=1)
assert all(((x - P[0]) / 1.95) ** 2 + ((y - P[1]) / 1.45) ** 2 < 1 for pts in LOOPS.values() for x, y in pts)
ALT = ("A shaded oval labelled U zero with a point labelled Fin 3 in its middle. Six loops in the shape of "
       "petals start and end at the point and spread out in six directions, with a gap on the right for the "
       "label. They are labelled 0 1 2, 0 2 1, 1 0 2, 1 2 0, 2 0 1 and 2 1 0. The loop 0 1 2 of the identity is "
       "grey. The three loops 0 2 1, 1 0 2 and 2 1 0 of the transpositions have one color, and the two loops 1 2"
       " 0 and 2 0 1 of the 3-cycles have another color.")


def name(p):
    """The label (sigma(0), sigma(1), sigma(2)) of the loop of p."""
    return "(" + ", ".join(str(v) for v in p) + ")"


@figure("f11-uafe-fin3", size=(W, H), alt=ALT)
def fin3(c):
    c.view(0, W, 0, H)
    c.region(OVAL, color="muted")
    c.label((0.55, 2.75), r"\mathcal{U}_0", pos="center", size="footnotesize")
    for p in PERMS:
        pts = LOOPS[p]
        c.curve(pts, color=KIND[p], width=0.9)
        mid_arrow(c, pts, color=KIND[p], at=0.25)
        tip = pts[len(pts) // 2]
        c.label(tip, name(p), pos=ANGLE[p], color=KIND[p], size="scriptsize", gap=2.5)
    c.point(P, r"\mathrm{Fin}(3)", pos=0, size="scriptsize", gap=4.0)
