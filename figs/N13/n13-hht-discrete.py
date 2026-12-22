"""N13, Chapter 3, fig:hht-discrete. The norms of the sections of the matrix 1/(i - j).

The section of size N is antisymmetric, so its norm is the largest eigenvalue of i times the matrix. The program
computes the norms for N = 2, 4, ..., 256 and checks that they increase, that they are below pi, and that the
sections of the sizes 2, 4, 10, 40 have the norms 1, 1.803, 2.484, 2.939.
"""

import numpy as np

from mhb.figlib import figure


def norm(N):
    d = np.subtract.outer(np.arange(N), np.arange(N)).astype(float)
    a = np.where(d == 0, 0.0, 1 / np.where(d == 0, 1.0, d))
    return float(np.linalg.eigvalsh(1j * a)[-1])


NS = [2 ** k for k in range(1, 9)]
V = [norm(N) for N in NS]
assert abs(V[0] - 1) < 1e-12 and all(a < b < np.pi for a, b in zip(V, V[1:]))
assert [round(norm(N), 3) for N in (4, 10, 40)] == [1.803, 2.484, 2.939]

ALT = ("Dots for the sizes N = 2, 4, 8, ..., 256 on a logarithmic scale. The heights increase from 1 for N = 2 by way of "
       "1.80 for N = 4 to a value a little below the dashed line at the height pi.")


@figure("n13-hht-discrete", size=(3.9, 2.2), aspect="auto", alt=ALT)
def discrete(c):
    c.axes(0, 8, 0, 3.5, xlabel="N", ylabel="", xticks=list(range(1, 9)), xticklabels=[str(N) for N in NS],
           yticks=[1, 2, 3], over=0.4)
    c.segment((0, np.pi), (8.3, np.pi), color="muted", width=0.7, dash="dashed")
    c.label((0, np.pi), r"\pi", pos="above right", color="muted", size="scriptsize")
    for k, v in enumerate(V, start=1):
        c.point((k, v), color="accent", r=1.9)
