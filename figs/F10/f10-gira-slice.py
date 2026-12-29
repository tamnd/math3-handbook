"""F10, Chapter 4, fig:gira-slice. The slice over the double cover p(w) = w^2 of the circle.

The cover E is the circle of the w, and p(w) = w^2. The point w = e^{i psi} is drawn at the angle 2 psi and the radius
1.3 + 0.3 cos(psi), so E runs twice around the base circle and crosses itself once, at the angle pi. The arc U of
the base is the set of the e^{i theta} with |theta| < 40 degrees, and its two lifts are s(e^{i theta}) = e^{i theta/2}
and s'(e^{i theta}) = -e^{i theta/2}. The program samples U at 60 points and checks that p(s(z)) = z = p(s'(z)),
that the two lifts are disjoint, and that p is one to one on each lift. It also checks that the drawn curve meets
itself only at the angle pi.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

HALF = math.radians(40)
THETA = np.linspace(-HALF, HALF, 60)
S = [cmath.exp(0.5j * t) for t in THETA]
S2 = [-w for w in S]
for t, w, w2 in zip(THETA, S, S2):
    z = cmath.exp(1j * t)
    assert abs(w * w - z) < 1e-12 and abs(w2 * w2 - z) < 1e-12
assert min(abs(w - w2) for w in S for w2 in S2) > 1.0                       # disjoint lifts
for lift in (S, S2):
    images = [w * w for w in lift]
    assert min(abs(a - b) for i, a in enumerate(images) for b in images[i + 1:]) > 1e-3    # one to one

BASE = 0.55


def drawn(psi):
    r = 1.3 + 0.3 * np.cos(psi)
    return np.stack([r * np.cos(2 * psi), r * np.sin(2 * psi)], axis=-1)


PSI = np.linspace(0, 2 * math.pi, 721)
P = drawn(PSI)
cross = [(i, j) for i in range(0, 360) for j in (i + 360,) if np.linalg.norm(P[i] - P[j]) < 0.02]
assert cross and all(abs(PSI[i] - math.pi / 2) < 0.05 for i, _ in cross)   # one crossing, at the angle pi

ALT = ("Two panels. In the first, a small circle is the base, with a colored arc U around its rightmost point. Around "
       "it a closed curve runs twice around and crosses itself once on the left; this is the cover E. Two colored "
       "pieces of the curve, an outer one and an inner one, both to the right, are the lifts of U, joined to U by "
       "dashed lines. In the second, the cover is drawn as a plain circle, with two colored arcs at opposite "
       "points, marked U s and U s prime.")


@figure("f10-gira-slice", size=(FULL * 0.85, 2.3), panels=2, alt=ALT)
def slice_fig(a, b):
    for c in (a, b):
        c.view(-1.8, 1.9, -1.75, 1.75)
    a.path(P, color="muted", width=0.7, closed=True)
    a.circle((0, 0), BASE, color="ink", width=0.8)
    a.arc((0, 0), BASE, -40, 40, color="accent", width=2.0)
    a.label((BASE, 0), "U", pos="left", color="accent", size="footnotesize", gap=4)
    lift1 = np.linspace(-HALF / 2, HALF / 2, 40)
    lift2 = lift1 + math.pi
    a.path(drawn(lift1), color="accent", width=2.0)
    a.path(drawn(lift2), color="accent", width=2.0)
    for psi in (lift1[0], lift1[-1]):
        a.segment(drawn(psi), BASE * np.array([math.cos(2 * psi), math.sin(2 * psi)]), color="muted", dash="dashed",
                  width=0.5)
    a.label(drawn(0.0), "s(U)", pos="right", color="accent", size="footnotesize", gap=3)
    a.label((1.3, 0.0), "s'(U)", pos="center", color="accent", size="footnotesize")
    a.label((1.75 * math.cos(math.radians(130)), 1.75 * math.sin(math.radians(130))), "E", pos="center",
            size="footnotesize")
    a.caption = "$p \\colon E \\to S^1$"
    b.circle((0, 0), 1.2, color="ink", width=0.8)
    b.arc((0, 0), 1.2, -20, 20, color="accent", width=2.0)
    b.arc((0, 0), 1.2, 160, 200, color="accent", width=2.0)
    b.label((1.2, 0), "(U, s)", pos="right", color="accent", size="footnotesize", gap=3)
    b.label((-1.2, 0), "(U, s')", pos="left", color="accent", size="footnotesize", gap=3)
    b.label((0, 1.2), "E", pos="above", size="footnotesize")
    b.caption = "two objects of $\\operatorname{el} F$"
