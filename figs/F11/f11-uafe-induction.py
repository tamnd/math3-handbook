"""F11, Chapter 4, fig:uafe-induction. The type of pairs (B, e) with e : A ~ B, contracted to its center.

The type sum_{B : U_i} (A ~ B) is a shaded blob. Its center (A, id_A) is a point near the middle, and five other
points stand for pairs (B, e), (B, e'), (C, f), (A, g) and (D, h). From each of them a curved arrow goes to the
center: the path of the contraction, taken backwards. The program checks that each arrow starts at its pair and
ends near the center, and that all points are inside the blob.
"""

import numpy as np

from f11uafe import bezier, shorten, winding
from mhb.figlib import figure

W, H = 4.6, 2.6
CENTER = np.array([2.3, 1.25])
PAIRS = {
    r"(B, e)": ((0.75, 1.95), "left"),
    r"(B, e')": ((0.85, 0.6), "left"),
    r"(C, f)": ((2.4, 2.1), "right"),
    r"(A, g)": ((3.85, 1.9), "right"),
    r"(D, h)": ((3.4, 0.6), "right"),
}
T = np.linspace(0, 2 * np.pi, 160, endpoint=False)
BLOB = np.stack([2.3 + (1.95 + 0.12 * np.sin(3 * T)) * np.cos(T),
                 1.3 + (1.12 + 0.08 * np.cos(2 * T)) * np.sin(T)], axis=1)


def inside(p):
    """True if the boundary of the blob winds once around p."""
    return winding(BLOB, p) == 1


def route(p, bend=0.18):
    """A curved path from the pair at p to the center, bent by `bend` to the left of the straight line (to the
    right if bend < 0), with ends cut."""
    a, b = shorten(p, CENTER, 0.1, 0.12)
    m = (a + b) / 2
    d = b - a
    n = np.array([-d[1], d[0]]) / np.hypot(*d)
    return bezier(a, m + bend * n, b)


ROUTES = {k: route(p, -0.18 if k == r"(D, h)" else 0.18) for k, (p, _) in PAIRS.items()}
assert inside(CENTER) and all(inside(p) for p, _ in PAIRS.values())
for k, (p, _) in PAIRS.items():
    r = ROUTES[k]
    assert np.hypot(*(r[0] - p)) < 0.11 and np.hypot(*(r[-1] - CENTER)) < 0.13
ALT = ("A shaded blob labelled sum over B in U i of A equivalent to B. Near its middle is a point labelled A, id A, "
       "the center. Five other points in the blob are labelled B, e; B, e prime; C, f; A, g and D, h. From each "
       "of these five points a curved arrow goes to the center.")


@figure("f11-uafe-induction", size=(W, H), alt=ALT)
def induction(c):
    c.view(0, W, 0, H)
    c.region(BLOB, color="muted")
    c.label((0.45, 2.45), r"\textstyle\sum_{B : \mathcal{U}_i} (A \simeq B)", pos="center", size="footnotesize")
    for k, (p, pos) in PAIRS.items():
        r = ROUTES[k]
        c.curve(r[:-1], color="series1", width=0.8)
        c.path([r[-2], r[-1]], color="series1", width=0.8, arrow="->")
        c.point(p, k, pos=pos, size="scriptsize")
    c.point(CENTER, r"(A, \mathrm{id}_A)", pos="below", size="scriptsize", color="series2", gap=4.0)
