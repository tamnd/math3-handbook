"""C6, Chapter 3, fig:fftp-eigenvalues. The eigenvalues of T_N and of C_N^{-1} T_N for t[k] = 0.9^|k|.

The program computes them with numpy and checks the two values that stand apart, 0.526 and 10."""

import math

import numpy as np

from mhb.figlib import FULL, figure

RHO = 0.9


def spectra(N):
    j = np.arange(N)
    T = RHO ** np.abs(j[:, None] - j[None, :])
    c = RHO ** np.minimum(j, N - j)
    C = c[(j[:, None] - j[None, :]) % N]
    R = np.linalg.inv(np.linalg.cholesky(C))
    return np.linalg.eigvalsh(T), np.linalg.eigvalsh(R @ T @ R.T)


NS = (64, 256, 1024)
DATA = {N: spectra(N) for N in NS}
for N in (256, 1024):
    s = DATA[N][1]
    apart = s[np.abs(s - 1) > 0.01]
    assert len(apart) == 2 and abs(apart[0] - 0.526) < 5e-4 and abs(apart[1] - 10) < 5e-3, (N, apart)
    assert 1 / 19 < DATA[N][0][0] and DATA[N][0][-1] < 19
ALT = ("Six rows of marks on a logarithmic axis from 0.05 to 20, two rows for each N of 64, 256 and 1024. The hollow "
       "circles of each upper row spread over the whole axis. The filled dots of each lower row sit at 1 or next to "
       "it, on a dotted line, except one at 0.526 and one at 10.")


@figure("c6-fftp-eigenvalues", size=(FULL, 2.5), aspect="auto", alt=ALT)
def eigenvalues(c):
    lo, hi = math.log10(0.05), math.log10(20)
    c.arrow((lo, 0), (hi + 0.06, 0), width=0.5)
    for t in (0.1, 1, 10):
        c.tick((math.log10(t), 0), (0, 1))
        c.label((math.log10(t), 0), f"{t:g}", pos="below", size="footnotesize", gap=2.6)
    c.segment((0, 0), (0, 6.6), color="ink", width=0.6, dash="dotted")
    for i, N in enumerate(NS):
        y = 5.6 - 2.1 * i
        T, S = DATA[N]
        c.label((lo - 0.04, y - 0.4), f"N = {N}", pos="left", size="footnotesize")
        # Marks closer than a third of a mark are drawn once.
        for vals, h, col, hollow in ((T, y, "ink", True), (S, y - 0.8, "accent", False)):
            last = -9.0
            for v in np.log10(vals):
                if v - last > 0.006 or v == math.log10(vals[-1]):
                    c.point((float(v), h), color=col, hollow=hollow, r=1.7)
                    last = v
    c.label((math.log10(0.526), 5.6 - 4.2 - 0.8), "0.526", pos="below", size="scriptsize", color="accent", gap=3)
    c.label((1, 5.6 - 4.2 - 0.8), "10", pos="right", size="scriptsize", color="accent", gap=4)
