"""C6, Chapter 6, fig:tfrq-griffin-lim. The error of the Griffin-Lim algorithm for four first records.

x[n] = cos(pi n^2/64) has the period 64, the window is the Hann window of length 16, and H = 4. The random first
records come from s <- (1664525 s + 1013904223) mod 2^32 with the values s/2^31 - 1 and the seeds 1, 4, 2, 6. The
program checks that no curve rises, and that the relative errors after 100 steps are 0.098, 0.028, 0.136 and 0.254.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

P, N, H, K = 64, 16, 4, 100
X = np.cos(np.pi * np.arange(P) ** 2 / 64)
W = 0.5 - 0.5 * np.cos(2 * np.pi * np.arange(N) / N)
PLACES = [(np.arange(N) + m * H) % P for m in range(P // H)]


def table(x):
    return np.array([np.fft.fft(x[i] * W) for i in PLACES])


def nearest(z):
    x, c = np.zeros(P), np.zeros(P)
    for row, i in zip(z, PLACES, strict=True):
        x[i] += np.fft.ifft(row).real * W
        c[i] += W * W
    return x / c


def record(s):
    out = []
    for _ in range(P):
        s = (1664525 * s + 1013904223) % 2 ** 32
        out.append(s / 2 ** 31 - 1)
    return np.array(out)


A = np.abs(table(X))


def errors(seed):
    x, out = record(seed), []
    for _ in range(K + 1):
        y = table(x)
        r = np.abs(y)
        out.append(float(np.linalg.norm(A - r) / np.linalg.norm(A)))
        x = nearest(A * np.where(r > 0, y / np.where(r > 0, r, 1), 1))
    return out


SEEDS = (1, 4, 2, 6)
E = [errors(s) for s in SEEDS]
for e in E:
    assert all(b <= a + 1e-13 for a, b in zip(e, e[1:], strict=False))
assert [round(e[-1], 3) for e in E] == [0.098, 0.028, 0.136, 0.254]

ALT = ("Four curves of the relative error against the number of steps from 0 to 100, on a logarithmic scale. All start "
       "between 0.78 and 0.92. None ever rises. After 100 steps they are at 0.098, 0.028, 0.136 and 0.254, and the "
       "last two are almost level.")


@figure("c6-tfrq-griffin-lim", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def griffin_lim(c):
    lo = -2
    c.axes(0, K, lo, 0, xlabel="i", ylabel=r"d(x_i)/\lVert A \rVert", xticks=[0, 25, 50, 75, 100],
           yticks=[-2, -1, 0], yticklabels=["0.01", "0.1", "1"], over=0.15,
           origin=(0, lo))
    for j, e in enumerate(E):
        c.polyline([(i, math.log10(v)) for i, v in enumerate(e)], color=f"series{j + 1}", width=1.1,
                   dash=("solid", "dashed", "dotted", "dash dot")[j])
