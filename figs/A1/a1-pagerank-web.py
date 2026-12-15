"""A1, Chapter 9, fig:pagerank-web. A web of eight pages with its PageRank for alpha = 0.85.

The links (pages 1 to 8): 1 -> 2, 3; 2 -> 3, 4; 3 -> 1; 4 -> 3, 5; 5 -> 6, 7, 8; 6 -> 5; 7 -> 5; 8 -> 5. The pages
5 to 8 link only among themselves. G = alpha M + (1 - alpha)/n J as in eq:mk-google, and the PageRank r solves
(I - alpha M) r = (1 - alpha)/n 1. The area of each disc is proportional to r_i. The method: the program solves this
system, checks it against the power method, and asserts the rank 0.3145 of page 5, the largest.
"""

import math

import numpy as np

from c9kit import bend

from mhb.figlib import figure, style, tint

LINKS = {1: [2, 3], 2: [3, 4], 3: [1], 4: [3, 5], 5: [6, 7, 8], 6: [5], 7: [5], 8: [5]}
N, ALPHA = 8, 0.85
M = np.zeros((N, N))
for j, out in LINKS.items():
    for i in out:
        M[i - 1, j - 1] = 1 / len(out)
assert np.allclose(M.sum(axis=0), 1)
G = ALPHA * M + (1 - ALPHA) / N * np.ones((N, N))
RANK = np.linalg.solve(np.eye(N) - ALPHA * M, (1 - ALPHA) / N * np.ones(N))
x = np.ones(N) / N
for _ in range(300):
    x = G @ x
assert np.allclose(x, RANK) and np.isclose(RANK.sum(), 1)
assert abs(RANK[4] - 0.3145) < 5e-5 and RANK.argmax() == 4
POS = {1: (0.0, 1.5), 2: (1.3, 1.9), 3: (0.3, 0.2), 4: (1.6, 0.6), 5: (3.0, 0.9), 6: (4.1, 1.8), 7: (4.4, 0.6),
       8: (3.5, -0.3)}
RAD = {p: 0.55 * math.sqrt(RANK[p - 1]) for p in POS}
SPOT = {1: 180, 2: 90, 3: 270, 4: 270, 5: 125, 6: 0, 7: 0, 8: 0}
ALT = ("Eight discs of different sizes joined by arrows. Four discs on the left link to each other and one arrow "
       "leads to a group of four on the right, where the largest disc, page 5, exchanges links with three others.")


@figure("a1-pagerank-web", size=(4.0, 2.3), alt=ALT)
def pagerank_web(c):
    for j, out in LINKS.items():
        for i in out:
            k = 0.12 if j in LINKS.get(i, []) else 0.0
            pts, _ = bend(POS[j], POS[i], RAD[j] + 0.04, RAD[i] + 0.06, k=k)
            c.path(pts, color="muted", width=style.VECTOR, arrow="->")
    for p, at in POS.items():
        c.circle(at, RAD[p], color="ink", width=style.CTRL, fill=tint("accent", 0.65))
        c.text(at, str(p), pos="center", size="footnotesize")
        u = (math.cos(math.radians(SPOT[p])), math.sin(math.radians(SPOT[p])))
        spot = (at[0] + (RAD[p] + 0.2) * u[0], at[1] + (RAD[p] + 0.12) * u[1])
        c.label(spot, f"{RANK[p - 1]:.2f}", pos="center", size="scriptsize", color="muted")
