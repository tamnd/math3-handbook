"""P2, Chapter 8, fig:perm-spearman (06-perm-kruskal.md). Ten curved pairs and their ranks.

The pairs of ex:perm-curved: x is 10 sorted uniform values on [0, 4] rounded to 0.01 and y = e^x plus normal noise
with standard deviation 3, rounded to 0.1 (numpy generator, seed 83). The right panel shows the ranks (R_i, S_i),
with the midrank 7.5 for the two values y = 9.4. The program checks r = 0.846 and rho_s = 0.809.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

rng = np.random.default_rng(83)
X = np.round(np.sort(rng.uniform(0, 4, 10)), 2)
Y = np.round(np.exp(X) + rng.normal(0, 3, 10), 1)


def midranks(v):
    s = sorted(v)
    return np.array([(s.index(t) + 1 + s.index(t) + s.count(t)) / 2 for t in v])


R, S = midranks(list(X)), midranks(list(Y))
assert abs(np.corrcoef(X, Y)[0, 1] - 0.846) < 5e-4
assert abs(np.corrcoef(R, S)[0, 1] - 0.809) < 5e-4
assert abs(Y.max() - 33.9) < 1e-9

ALT = ("Left: ten points with x from 0.18 to 3.55 and y from 2 to 33.9. Nine points lie below 12 and rise slowly; "
       "the last point, at x = 3.55, is far above them at 33.9. Right: the same pairs as ranks on a 10 by 10 grid. "
       "The points lie near the diagonal, with small steps away from it, and the far point is the top right corner.")


@figure("p2-perm-spearman", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def sp(a, b):
    a.axes(0, 4, 0, 36, xlabel="x", ylabel="y", xticks=[1, 2, 3, 4], yticks=[10, 20, 30], over=0.25)
    for x, y in zip(X, Y):
        a.point((float(x), float(y)), color="accent", r=1.8)
    b.axes(0, 10.5, 0, 10.5, xlabel="R", ylabel="S", xticks=[1, 5, 10], yticks=[1, 5, 10], over=0.4)
    b.grid(1, 10, 1, 10, step=1)
    for r, s in zip(R, S):
        b.point((float(r), float(s)), color="accent", r=1.8)
