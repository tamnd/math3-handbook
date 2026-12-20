"""C5, Chapter 7, fig:kmc-lloyd. Four steps of Lloyd's algorithm on 90 simulated points, 30 around each of (0, 0),
(4, 0) and (2, 3.4) with standard deviation 0.6 in each coordinate (seed 20261224), from the poor start
m_1 = (-1, -1), m_2 = (-1, 0), m_3 = (-1, 1). Panel t shows the clusters of the assignment step t, the centres
before the update step (hollow) and after it (filled), with an arrow between them. The program checks the
objective 294.04, 89.22, 65.93 and 64.14 after the four update steps, that the objective never increases, that the
fourth assignment changes no label, and that the final clusters are the three groups (adjusted Rand index 1), with
the within-cluster sum of squares 64.1397 of the groups."""

import numpy as np

from _kmc import Rng, ari, assign, blobs, mark, means, wcss
from mhb.figlib import FULL, figure

X, G = blobs(Rng(20261224), [(0, 0), (4, 0), (2, 3.4)], [30] * 3, 0.6)
M = np.array([[-1.0, -1.0], [-1.0, 0.0], [-1.0, 1.0]])
LAB, _ = assign(X, M)
STEPS = []                                        # (labels, old centres, new centres, objective)
for t in range(4):
    new = means(X, LAB, M)
    STEPS.append((LAB, M, new, wcss(X, LAB, new)))
    M = new
    nxt, _ = assign(X, M, LAB)
    if t < 3:
        assert (nxt != LAB).any()
    else:
        assert (nxt == LAB).all()                 # the algorithm stops after the fourth step
    LAB = nxt
TRACE = [s[3] for s in STEPS]
assert [round(w, 2) for w in TRACE] == [294.04, 89.22, 65.93, 64.14]
assert all(a >= b for a, b in zip(TRACE, TRACE[1:]))
assert ari(LAB, G) == 1 and round(wcss(X, G), 4) == 64.1397
assert X[:, 0].min() > -1.6 and X[:, 0].max() < 5.6 and X[:, 1].min() > -1.6 and X[:, 1].max() < 5

ALT = ("Four small panels of the same 90 points in three round groups: lower left, lower right and top. Three "
       "centres start in a column at the far left. In panel 1 the clusters cut across the groups: the crosses take "
       "the top group and part of the lower right one, and the objective is 294.04. In panels 2 and 3 the centres move out toward the groups, and the "
       "objective falls to 89.22 and 65.93. In panel 4 each centre sits in its own group and the objective is "
       "64.14.")


@figure("c5-kmc-lloyd", size=(FULL, 1.75), panels=4, alt=ALT)
def lloyd(*panels):
    for t, (c, (lab, old, new, w)) in enumerate(zip(panels, STEPS)):
        c.view(-1.7, 5.7, -1.7, 5.1)
        for x, j in zip(X, lab):
            mark(c, x, j, s=0.09, r=0.8)
        for p, q in zip(old, new):
            c.point(tuple(p), color="ink", hollow=True, r=1.8)
            if np.linalg.norm(q - p) > 0.3:
                c.arrow(tuple(p), tuple(q), color="ink", width=0.5)
            c.point(tuple(q), color="ink", r=1.8)
        c.caption = rf"step {t + 1}, $W = {w:.2f}$"
