"""P4, Chapter 4, fig:mixt-metropolis. A Metropolis chain on a target with two modes.

Panel (a) shows the target on {0, ..., 30} and the bottleneck between 14 and 15. Panel (b) shows a simulated path of
20000 steps from the mode 7.
"""

import numpy as np
from _mixt import two_modes

from mhb.figlib import FULL, figure

SEED, STEPS = 1, 20000
P, PI = two_modes()
assert abs(PI[:15].sum() - 0.4998) < 5e-5
phi = PI[14] * P[14, 15] / PI[:15].sum()
assert abs(phi * 1e4 - 4.115) < 5e-4

rng = np.random.default_rng(SEED)
x = np.empty(STEPS + 1, dtype=int)
x[0] = 7
for t in range(STEPS):
    y = x[t] + (1 if rng.random() < 0.5 else -1)
    x[t + 1] = y if 0 <= y <= 30 and rng.random() * PI[x[t]] < PI[y] else x[t]
FIRST = int(np.argmax(x == 23))
BACK = FIRST + int(np.argmax(x[FIRST:] == 7))
assert (FIRST, BACK) == (4992, 14641)

# The eigenvalues, the sign of the second eigenfunction, and the mixing time of the chain that is kept in A.
root = np.sqrt(PI)
values, vectors = np.linalg.eigh(P * root[:, None] / root[None, :])
assert abs(values[0] + 0.697) < 5e-4 and abs((1 - values[-2]) * 1e4 - 1.574) < 5e-4
f2 = vectors[:, -2] / root
assert abs(f2[15]) < 1e-9 and (f2[:15] * f2[0] > 0).all() and (f2[16:] * f2[0] < 0).all()
INNER = P[:15, :15].copy()
INNER[14, 14] += P[14, 15]
law, power, steps = PI[:15] / PI[:15].sum(), np.eye(15), 0
while 0.5 * np.abs(power - law).sum(axis=1).max() > 0.25:
    power, steps = power @ INNER, steps + 1
assert steps == 20

ALT = ("Panel a shows the target law as bars over the states 0 to 30, with equal modes at 7 and 23 and almost no mass "
       "near 15. A dashed line between 14 and 15 marks the bottleneck. Panel b shows a path of 20000 steps that "
       "stays near 7 for a long time, crosses to the region near 23, and later crosses again.")


@figure("p4-mixt-metropolis", size=(FULL, 2.0), panels=2, ratios=(1, 1.7), share=False, aspect="auto", alt=ALT)
def metropolis(a, b):
    a.axes(0, 30, 0, 0.18, xlabel=r"x", ylabel=r"\pi(x)", xticks=[7, 15, 23], yticks=[0.1], over=0.02, zero="")
    for k, p in enumerate(PI):
        if p > 5e-4:
            a.path([(k, 0), (k, p)], color="series1" if k <= 14 else "series2", width=1.6)
    a.path([(14.5, 0), (14.5, 0.17)], color="muted", width=0.6, dash="dashed")
    a.label((3.2, 0.14), r"A", pos="center", color="series1", size="footnotesize")
    a.caption = r"the target"
    b.axes(0, STEPS, 0, 30, xlabel=r"t", ylabel=r"X_t", xticks=[10000, 20000], yticks=[7, 23], over=2.0, zero="")
    pts = []
    for s in range(0, STEPS, 40):
        w = x[s:s + 40]
        i, j = sorted((int(w.argmin()), int(w.argmax())))
        pts += [(s + i, int(w[i])), (s + j, int(w[j]))]
    b.path(pts, color="ink", width=0.35)
    b.caption = r"a simulated path"
