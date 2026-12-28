"""D9, Chapter 1, fig:wcub-annihilator. The subspace H = {000, 110} of F_2^3 and its annihilator, the set of the s with
s . h = 0 for all h in H. Checked: the annihilator is {000, 001, 110, 111}, it is closed under addition, and
|H| |H^perp| = 8."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

from itertools import product  # noqa: E402

WORDS = list(product((0, 1), repeat=3))
H = {(0, 0, 0), (1, 1, 0)}
PERP = {s for s in WORDS if all(sum(a * b for a, b in zip(s, h)) % 2 == 0 for h in H)}
assert PERP == {(0, 0, 0), (0, 0, 1), (1, 1, 0), (1, 1, 1)}
assert all(tuple((a + b) % 2 for a, b in zip(s, t)) in PERP for s in PERP for t in PERP)
assert len(H) * len(PERP) == 8

ALT = ("Two cubes side by side with a three-letter word of zeros and ones at each corner. In the left cube two corners "
       "are filled, 000 and 110. In the right cube four corners are filled, 000, 001, 110 and 111, and they span a "
       "shaded plane through the cube.")


def at(w):
    """The word 000 is at the lower left in front; the first letter runs to the right, the second to the back, the
    third up."""
    a, b, c = w
    return (2.0 * a + 0.9 * b, 2.0 * c + 0.7 * b)


HIDDEN = (0, 1, 0)
EDGES = [(u, v) for u in WORDS for v in WORDS if u < v and sum(p != q for p, q in zip(u, v)) == 1]


@figure("d9-wcub-annihilator", size=(4.4, 2.3), panels=2, aspect="equal", alt=ALT)
def draw(p, q):
    plane = [(0, 0, 0), (1, 1, 0), (1, 1, 1), (0, 0, 1)]
    assert set(plane) == PERP
    q.region([at(w) for w in plane], color="accent", k=0.85)
    for c, filled, sym in ((p, H, "H"), (q, PERP, r"H^{\perp}")):
        for u, v in EDGES:
            back = HIDDEN in (u, v)
            c.segment(at(u), at(v), color="muted" if back else "ink", width=style.CTRL,
                      dash="dashed" if back else "solid")
        for w in WORDS:
            c.point(at(w), "".join(map(str, w)), pos=("below" if w[2] == 0 else "above") +
                    (" left" if w[1] == 0 else " right"), hollow=w not in filled, r=2.6, size="footnotesize")
        c.label((1.45, -0.55), sym, pos="below")
