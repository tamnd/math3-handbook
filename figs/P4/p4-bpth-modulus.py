"""P4, Chapter 11, fig:bpth-modulus. The largest increments of five paths against Levy's modulus.

For five paths with 2^20 steps the program finds M(h), the largest |B(t + h) - B(t)| over the grid times t, for
h = 2^-j. It checks the bounds of the caption and the table in the solution of exr:bpth-compute.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bpth import largest, levy, walk

J = np.arange(2, 21)
H = 2.0 ** -J
M = np.array([[largest(b, int(j)) for j in J] for b in (walk(s, 20) for s in range(1, 6))])
Q = M / levy(H)
assert np.all((Q[:, 8:17] > 0.93) & (Q[:, 8:17] < 1.23)) and J[8] == 10 and J[16] == 18
TABLE = np.array([[1.041, 1.166, 1.047, 1.064, 0.957], [1.248, 1.048, 1.019, 0.981, 1.063],
                  [0.950, 1.144, 1.187, 0.994, 1.066], [1.424, 1.138, 1.115, 1.010, 0.876],
                  [1.324, 1.021, 0.968, 1.016, 0.915]])
assert np.all(np.abs(Q[:, [2, 6, 10, 14, 18]] - TABLE) < 5.1e-4)
assert np.all((M / np.sqrt(H) > 1.3) & (M / np.sqrt(H) < 5.7)) and np.all((Q > 0.7) & (Q < 1.9))
assert Q[:, 0].max() - Q[:, 0].min() > 1 and np.ptp(Q[:, 18]) < 0.2
COLORS = ("series1", "series2", "series3", "ink", "muted")

ALT = ("Two panels of dots for five paths against j from 2 to 20. In the first one the dots lie near a dashed curve that "
       "rises from 0 at j = 0 to 5.3 at j = 20. In the second one the quotients are spread between 0.7 and 1.9 at j = 2, and "
       "they come close to the level 1 as j grows, with a spread of about 0.2 at j = 20.")


@figure("p4-bpth-modulus", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def modulus(a, b):
    a.axes(0, 20, 0, 6, xlabel="j", ylabel=r"M(h)/\sqrt{h}", xticks=[5, 10, 15, 20], yticks=[2, 4], over=0.6)
    b.axes(0, 20, 0, 2, xlabel="j", ylabel="M(h)/g(h)", xticks=[5, 10, 15, 20], yticks=[0.5, 1, 1.5], over=0.6)
    a.path([(float(x), float(np.sqrt(2 * x * np.log(2)))) for x in np.linspace(0, 20, 81)], color="ink", dash="dashed",
           width=0.8)
    b.path([(0, 1), (20, 1)], color="ink", dash="dashed", width=0.8)
    for m, q, col in zip(M, Q, COLORS):
        for j, y, z in zip(J, m / np.sqrt(H), q):
            a.point((int(j), round(float(y), 4)), color=col, r=1.0)
            b.point((int(j), round(float(z), 4)), color=col, r=1.0)
