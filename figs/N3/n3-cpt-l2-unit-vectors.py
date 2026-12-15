"""N3, Chapter 4, fig:cpt-l2-unit-vectors.

The first three unit vectors e^(1), e^(2), e^(3) of l^2, drawn in R^3 by an oblique projection. Each has norm 1,
so all lie in the closed unit ball, and any two are at distance sqrt 2. The same holds for all the unit vectors
e^(n), so no subsequence of e^(n) is a Cauchy sequence.

The program checks the distances in R^3 before it projects: |e^(i) - e^(j)| = sqrt 2 for i different from j.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

E = np.eye(3)
for i in range(3):
    for j in range(i + 1, 3):
        assert abs(np.linalg.norm(E[i] - E[j]) - math.sqrt(2)) < 1e-12


def P(v):
    return (v[1] - 0.55 * v[0], v[2] - 0.4 * v[0])


ALT = ("Three arrows of length 1 leave the origin, along three axes in space drawn in perspective. Their tips "
       "e1, e2 and e3 are joined by dashed segments, each marked with the length square root of 2.")


@figure("n3-cpt-l2-unit-vectors", size=(FULL, 1.9), alt=ALT)
def unit(c):
    c.view(-2.4, 2.4, -0.75, 1.2)
    o = (0, 0)
    for i in range(3):
        c.segment(o, P(-0.25 * E[i]), color="muted", width=0.5, dash="dashed")
        c.arrow(o, P(E[i]), color="ink", width=0.9)
    names = ["e^{(1)}", "e^{(2)}", "e^{(3)}"]
    poss = ["below left", "right", "above"]
    for i in range(3):
        c.point(P(E[i]), names[i], pos=poss[i], color="accent", r=1.6)
    for i, j in ((0, 1), (1, 2), (0, 2)):
        p, q = P(E[i]), P(E[j])
        c.segment(p, q, color="accent", width=0.8, dash="dashed")
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        pos = {(0, 1): "below", (1, 2): "above right", (0, 2): "above left"}[(i, j)]
        c.label(m, r"\sqrt{2}", pos=pos, size="scriptsize", color="accent")
    c.point(o, "0", pos="below right", r=1.2)
