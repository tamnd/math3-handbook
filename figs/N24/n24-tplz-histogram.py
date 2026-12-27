"""N24, Chapter 10, fig:tplz-histogram. The 60 eigenvalues of T_60(a) for a = 2 cos(t) + cos(2t), in rising order.

The curve is the symbol in rising order. The program finds it from 40000 equally spaced angles: the value at the fraction t
is the sorted value with the index 40000 t. It checks the range [-3/2, 3] of a, and that the largest distance between an
eigenvalue and the curve at (j - 1/2)/60 is less than 0.1.
"""

import numpy as np

from mhb.figlib import FULL, figure

N, K = 60, 40000
_i = np.arange(N)
_d = np.abs(_i[:, None] - _i[None, :])
EIG = np.linalg.eigvalsh(np.where(_d == 1, 1.0, 0.0) + np.where(_d == 2, 0.5, 0.0))
_t = 2 * np.pi * (np.arange(K) + 0.5) / K
VAL = np.sort(2 * np.cos(_t) + np.cos(2 * _t))
assert abs(VAL[0] + 1.5) < 1e-6 and abs(VAL[-1] - 3) < 1e-6
assert -1.5 < EIG[0] and EIG[-1] < 3
_at = VAL[((np.arange(N) + 0.5) / N * K).astype(int)]
assert np.max(np.abs(EIG - _at)) < 0.1
CURVE = [(0.0, -1.5)] + [(float((j + 0.5) / K), float(VAL[j])) for j in range(100, K, 200)] + [(1.0, 3.0)]

ALT = ("Sixty dots that rise from about -1.5 at the left to about 3 at the right. They lie very close to a curve that starts at "
       "-1.5, is flat at first, has a corner at the height -1, and then rises to 3, where it becomes flat again.")


@figure("n24-tplz-histogram", size=(FULL * 0.85, 2.5), aspect="auto", alt=ALT)
def histogram(c):
    c.axes(0, 1, -1.6, 3.4, xlabel="t", ylabel=r"\lambda", xticks=[0.25, 0.5, 0.75, 1], yticks=[-1, 1, 2, 3],
           xticklabels=["0.25", "0.5", "0.75", "1"], over=0.05, zero="0", origin=(0, 0))
    c.polyline(CURVE, color="muted", width=1.0)
    c.points([((j + 0.5) / N, float(v)) for j, v in enumerate(EIG)], color="series1", r=1.3)
