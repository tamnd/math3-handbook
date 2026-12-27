"""N24, Chapter 3, fig:hske-smooth. The singular values of the kernels (x - y)_+^r / r! for r = 0, 1, 2.

For r = 0 they are 1/((n - 1/2) pi). For r = 1 and r = 2 they come from the midpoint rule with 400 cells, where the
kernel of r = 0 has the value 1/2 on the diagonal. The program checks the values of the table, and that n^(r + 1/2) s_n
falls, so that all dots after the first lie below the line through s_1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

M, N = 400, 24
_x = (np.arange(M) + 0.5) / M
_d = _x[:, None] - _x[None, :]
SV = [np.array([1 / ((n - 0.5) * math.pi) for n in range(1, N + 1)])]
for _r in (1, 2):
    SV.append(np.linalg.svd(np.where(_d > 0, _d, 0) ** _r / math.factorial(_r) / M, compute_uv=False)[:N])
for _s, _v in zip(SV, ((0.6366, 0.2122, 0.09095, 0.04244, 0.02054), (0.28441, 0.045383, 0.0082714, 0.0018017, 0.00042219),
                       (0.090811, 0.009027, 0.00075226, 7.6438e-5, 8.6585e-6))):
    assert all(abs(_s[n - 1] / v - 1) < 1e-3 for n, v in zip((1, 2, 4, 8, 16), _v))
for _r, _s in enumerate(SV):
    _t = np.arange(1, N + 1) ** (_r + 0.5) * _s
    assert (np.diff(_t) < 0).all()

ALT = ("Three rows of dots for n from 1 to 24 with logarithmic scales on both axes. The rows for r = 0, 1 and 2 start at "
       "0.64, 0.28 and 0.09 and fall more steeply for larger r. At n = 24 they are near 0.014, 0.0002 and 0.000003. A "
       "dashed straight line starts at the first dot of each row, and all other dots are below their line.")
assert all(abs(math.log10(s[-1] / v)) < 0.1 for s, v in zip(SV, (0.0136, 1.9e-4, 2.5e-6)))


@figure("n24-hske-smooth", size=(FULL * 0.8, 2.7), aspect="auto", alt=ALT)
def smooth(c):
    top = math.log10(N)
    c.axes(0, 1.45, -6, 0.4, xlabel="n", ylabel="s_n", xticks=[math.log10(n) for n in (1, 2, 5, 10, 20)],
           xticklabels=["1", "2", "5", "10", "20"], yticks=[-6, -4, -2, 0],
           yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"], over=0.07, zero="", origin=(0, -6))
    for r, s in enumerate(SV):
        col = f"series{r + 1}"
        a = math.log10(s[0])
        c.segment((0, a), (top, a - (r + 0.5) * top), color=col, width=0.9, dash="dashed")
        c.points([(math.log10(n + 1), math.log10(v)) for n, v in enumerate(s)], color=col, r=1.4)
        c.label((top, math.log10(s[-1])), f"r = {r}", pos="right", size="footnotesize", color=col, gap=4)
