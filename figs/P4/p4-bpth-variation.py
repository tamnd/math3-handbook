"""P4, Chapter 11, fig:bpth-variation. The sums of the absolute increments of five paths.

V_n is the sum of |B(t + h) - B(t)| over the multiples t of h = 2^-n in [0, 1]. The program checks the bounds of the
caption for n >= 14 and that V_n grows with n.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bpth import variation, walk

N = np.arange(21)
V = np.array([[variation(b, int(n)) for n in N] for b in (walk(s, 20) for s in range(1, 6))])
Q = V * 2.0 ** (-N / 2)
LIMIT = float(np.sqrt(2 / np.pi))
assert abs(LIMIT - 0.7979) < 5e-5 and np.all((Q[:, 14:] > 0.791) & (Q[:, 14:] < 0.805))
assert np.all(np.diff(V, axis=1) >= 0) and 0.2 < Q.min() and Q.max() < 1.8
assert np.all(np.abs(np.log2(V[:, 10:]) - N[10:] / 2 - np.log2(LIMIT)) < 0.1)
COLORS = ("series1", "series2", "series3", "ink", "muted")

ALT = ("Two panels for five paths against n from 0 to 20. In the first one the logarithms of the sums rise and come close "
       "to a dashed straight line, which ends near 9.7. In the second one the quotients are spread between 0.2 and "
       "1.8 for small n, and the curves meet near the dashed level 0.8 as n grows.")


@figure("p4-bpth-variation", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def sums(a, b):
    a.axes(0, 20, -2, 10, xlabel="n", ylabel=r"\log_2 V_n(1)", xticks=[5, 10, 15, 20], yticks=[0, 5, 10], over=0.9,
           origin=(0, -2), zero="")
    b.axes(0, 20, 0, 1.8, xlabel="n", ylabel=r"2^{-n/2}\,V_n(1)", xticks=[5, 10, 15, 20], yticks=[0.5, 1, 1.5], over=0.9)
    for v, q, col in zip(V, Q, COLORS):
        a.path([(int(n), round(float(np.log2(x)), 4)) for n, x in zip(N, v)], color=col, width=0.8)
        b.path([(int(n), round(float(x), 4)) for n, x in zip(N, q)], color=col, width=0.8)
    a.path([(0, float(np.log2(LIMIT))), (20, 10 + float(np.log2(LIMIT)))], color="ink", dash="dashed", width=0.8)
    b.path([(0, LIMIT), (20, LIMIT)], color="ink", dash="dashed", width=0.8)
