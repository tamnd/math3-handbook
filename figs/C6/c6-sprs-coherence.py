"""C6, Chapter 9, fig:sprs-coherence. The sizes of the products of spikes and cosines in R^16.

Column k is the cosine vector c_k with the entries sqrt(2/16) cos(pi k (n + 1/2)/16), n = 0, ..., 15, and c_0 = 1/4.
Row n is the product with the spike e_n. The program checks that the cosines are orthonormal and that the largest size
is sqrt(2/16) cos(pi/32) = 0.35185.
"""

import math

import numpy as np

from mhb.figlib import FILL, FULL, figure, tint

M = 16
C = np.array([[0.25 if k == 0 else math.sqrt(2 / M) * math.cos(math.pi * k * (n + 0.5) / M) for k in range(M)]
              for n in range(M)])
assert np.allclose(C.T @ C, np.eye(M))
MU = float(np.abs(C).max())
assert abs(MU - math.sqrt(2 / M) * math.cos(math.pi / 32)) < 1e-12 and round(MU, 5) == 0.35185

ALT = ("A square of 16 by 16 cells, one for each pair of a spike and a cosine, shaded by the size of their product. The "
       "dark cells lie on arcs and all have nearly the same tint: no value is above 0.352. Beside it a scale from 0 to 0.352.")


@figure("c6-sprs-coherence", size=(FULL * 0.62, 2.1), aspect="equal", alt=ALT)
def coherence(a):
    for n in range(M):
        for k in range(M):
            y = M - 1 - n
            a.path([(k, y), (k + 1, y), (k + 1, y + 1), (k, y + 1)], color=None, closed=True, layer=FILL,
                   fill=tint("accent", 1 - 0.9 * abs(C[n, k]) / MU))
    a.polygon([(0, 0), (M, 0), (M, M), (0, M)], width=0.5)
    for i in (0, 15):
        a.label((i + 0.5, 0), str(i), pos="below", size="scriptsize")
        a.label((0, M - i - 0.5), str(i), pos="left", size="scriptsize")
    a.label((M / 2, 0), "k", pos="below", size="footnotesize")
    a.label((0, M / 2), "n", pos="left", size="footnotesize")
    for s in range(24):
        y = s * M / 24
        a.path([(19, y), (20, y), (20, y + M / 24), (19, y + M / 24)], color=None, closed=True, layer=FILL,
               fill=tint("accent", 1 - 0.9 * (s + 0.5) / 24))
    a.polygon([(19, 0), (20, 0), (20, M), (19, M)], width=0.5)
    a.label((20, 0), "0", pos="right", size="scriptsize")
    a.label((20, M), "0.352", pos="right", size="scriptsize")
