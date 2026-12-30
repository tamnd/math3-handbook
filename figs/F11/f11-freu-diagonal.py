"""F11, Chapter 10, fig:freu-diagonal. The steps along the diagonal from pi_1(S^1) to pi_n(S^n).

The groups pi_k(S^k) for k = 1, 2, 3, 4 and n stand on a line that goes down to the right, as on the diagonal of
fig:freu-table, with dots between pi_4(S^4) and pi_n(S^n). Each arrow is the map pi_k(sigma). The first arrow is
marked as a surjection by the theorem and an isomorphism by Chapter 9; each later arrow is marked as an isomorphism
by part 1 of thm:freu-spheres. The program checks that the nodes are evenly spaced along one line.
"""

import numpy as np

from mhb.figlib import figure

W, H = 4.6, 2.3
START, STEP = np.array([0.55, 1.95]), np.array([0.82, -0.36])
NODES = [START + i * STEP for i in range(6)]
NAMES = [r"\pi_1(S^1)", r"\pi_2(S^2)", r"\pi_3(S^3)", r"\pi_4(S^4)", r"\cdots", r"\pi_n(S^n)"]
for i in range(1, 6):
    assert np.allclose(NODES[i] - NODES[i - 1], STEP)

ALT = ("Groups on a line going down to the right: pi_1(S^1), pi_2(S^2), pi_3(S^3), pi_4(S^4), dots, pi_n(S^n), "
       "joined by arrows. The first arrow is marked onto by the theorem and an isomorphism by Chapter 9; the later "
       "arrows are marked with the sign of isomorphism.")


@figure("f11-freu-diagonal", size=(W, H), alt=ALT)
def diagonal(c):
    c.view(0, W, 0, H)
    u = STEP / np.linalg.norm(STEP)
    for p, name in zip(NODES, NAMES):
        c.label(p, name, pos="center")
    for i in range(5):
        p, q = NODES[i] + 0.3 * u, NODES[i + 1] - 0.3 * u
        c.arrow(p, q, width=0.6, color="accent" if i == 0 else "ink")
        mid = (p + q) / 2
        if i == 0:
            c.text(mid + (0.12, 0.12), "onto; iso by Chapter 9", pos="right", size="scriptsize", color="accent")
        else:
            c.label(mid, r"\cong", pos="above right", size="footnotesize")
