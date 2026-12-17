"""N10, Chapter 6, fig:rotn-tongues. The Arnold tongues of the family eq:rotn-arnold and two of its staircases.

Panel (a): the tongues T_{p/q} with q <= 5 in the (omega, K) square [0, 1]^2. Their edges are found by
alg:rotn-tongue at 41 heights K = j/40, with the displacement of F^q - p maximized and minimized over a grid of
3000 points; the tongues with p/q > 1/2 are the mirror images of those with p/q < 1/2, since rho(1 - omega) =
1 - rho(omega) for this family. Panel (b): rho(omega) on [0.3, 0.45] for K = 1/2 and K = 1 from orbits of 2000
steps. The program checks that the tongue of 0 has the half width K / 2 pi, that the tongues widen as K grows,
that the edges of the tongue of 1/2 at K = 1 are 0.4630 and 0.5370, and that the steps at 1/3, 2/5 and 3/8 are
more than 5 times wider at K = 1 than at K = 1/2.
"""

import math

import numpy as np
from n10rotn import arnold, rho_curve, rotation_number, tongue

from mhb.figlib import FULL, figure, style

KS = [j / 40 for j in range(41)]
FRACS = [(1, 5), (1, 4), (1, 3), (2, 5), (1, 2)]
EDGES = {}
for p, q in FRACS:
    EDGES[(p, q)] = [(0.0, p / q, p / q)] + [(k, *tongue(p, q, k, grid=3000, steps=40)) for k in KS[1:]]
for k, a, b in EDGES[(1, 2)]:
    assert abs(a + b - 1) < 1e-6
for (p, q), rows in EDGES.items():
    assert all(r[2] - r[1] >= s[2] - s[1] - 1e-9 for s, r in zip(rows, rows[1:])), (p, q)
_, a, b = EDGES[(1, 2)][-1]
assert abs(a - 0.4630) < 2e-4 and abs(b - 0.5370) < 2e-4
a0, b0 = tongue(0, 1, 0.6)
assert abs(b0 - 0.6 / (2 * math.pi)) < 1e-6 and abs(a0 + 0.6 / (2 * math.pi)) < 1e-6
assert abs(rotation_number(arnold(0.95, 0.6), 4000) - 1) < 1e-3
W = np.linspace(0.3, 0.45, 901)
RHO = {k: rho_curve(W, k, 2000) for k in (0.5, 1.0)}
for p, q in ((1, 3), (2, 5), (3, 8)):
    wide = tongue(p, q, 1.0)
    thin = tongue(p, q, 0.5)
    assert wide[1] - wide[0] > 5 * (thin[1] - thin[0]), (p, q)

ALT = ("Two panels. Left: the unit square of omega and K with thin shaded wedges rising from the points 1/5, 1/4, "
       "1/3, 2/5, 1/2 and their mirror images on the bottom edge, widening upward, the widest at 1/2; two "
       "triangles at the left and right sides are the tongue of 0. Right: two nondecreasing curves over [0.3, "
       "0.45]; the black one has clear flat steps at 1/3, 3/8 and 2/5, the grey one is almost a straight line.")


def mirror(rows):
    return [(k, 1 - b, 1 - a) for k, a, b in rows]


@figure("n10-rotn-tongues", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def tongues(a, b):
    a.view(-0.08, 1.1, -0.1, 1.12)
    tz = [(k, -k / (2 * math.pi), k / (2 * math.pi)) for k in KS]
    shapes = [[(0, 0)] + [(r[2], r[0]) for r in tz] + [(0, 1)],
              [(1, 0)] + [(1 - r[2], r[0]) for r in tz] + [(1, 1)]]
    for (p, q), rows in EDGES.items():
        for rr in ([rows] if (p, q) == (1, 2) else [rows, mirror(rows)]):
            shapes.append([(r[1], r[0]) for r in rr] + [(r[2], r[0]) for r in reversed(rr)])
    for s in shapes:
        a.region(s, color="accent", k=0.55, edge="accent", width=0.3)
    a.axes(0, 1, 0, 1, xlabel="\\omega", ylabel="K", xticks=[0.5, 1], yticks=[0.5, 1], over=0.05)
    b.view(0.29, 0.465, 0.285, 0.455)
    b.axes(0.3, 0.45, 0.3, 0.44, xlabel="\\omega", ylabel="\\rho", xticks=[0.35, 0.4, 0.45],
           yticks=[1 / 3, 3 / 8, 2 / 5], yticklabels=["\\tfrac13", "\\tfrac38", "\\tfrac25"],
           origin=(0.3, 0.3), zero="", over=0.01)
    for k, col in ((0.5, "muted"), (1.0, "ink")):
        b.path([(w, r) for w, r in zip(W, RHO[k]) if 0.3 <= r <= 0.44], color=col, width=style.VECTOR)
