"""N13, Chapter 7, fig:hbm-decay. The share of [0, 1) where |f - f_Q| > alpha for three functions.

Each function is given by its means on 2^14 cells and divided by its largest mean oscillation over the dyadic intervals. They are
log x, the periodic Hilbert transform of a function with random
values 1 and -1 on 64 equal intervals, and a random sum of Haar functions. The
program checks that all three curves are below the bound e exp(-alpha/(2e)) of eq:hbm-john-nirenberg.
"""

import numpy as np

from mhb.figlib import FULL, figure

M = 14
N = 2 ** M


def largest(f):
    best, s = 0.0, N
    while s > 1:
        b = f.reshape(N // s, s)
        best = max(best, np.abs(b - b.mean(axis=1, keepdims=True)).mean(axis=1).max())
        s //= 2
    return best


x = np.arange(N + 1) / N
prim = np.where(x > 0, x * np.log(np.where(x > 0, x, 1)) - x, 0)
logs = np.diff(prim) * N
rng = np.random.default_rng(7)
c = np.fft.fft(np.repeat(rng.integers(0, 2, 64) * 2.0 - 1, N // 64))
k = np.fft.fftfreq(N, 1 / N)
c[N // 2] = 0
hilbert = np.fft.ifft(-1j * np.sign(k) * c).real
haar = np.zeros(1)
for _ in range(M):
    u = rng.uniform(-1, 1, len(haar))
    haar = np.stack([haar + u, haar - u], axis=1).ravel()

A = np.linspace(0, 12, 481)
CURVES = []
for f in (logs, hilbert, haar):
    f = f / largest(f)
    d = np.sort(np.abs(f - f.mean()))
    share = 1 - np.searchsorted(d, A, side="right") / N
    assert np.all(share <= np.exp(1 - A / (2 * np.e)))
    CURVES.append([(a, float(np.log10(s))) for a, s in zip(A.tolist(), share) if s >= 1e-3])
assert abs(largest(logs) - 2 / np.e) < 1e-6
LOGS = [y for a, y in CURVES[0] if abs(a - 4) < 1e-9]
assert abs(10 ** LOGS[0] - np.exp(-1 - 8 / np.e)) < 1e-3

ALT = ("Curves on a logarithmic scale from 1 down to 0.001 over alpha from 0 to 12. A straight line, the bound, falls from the "
       "level 1 at alpha = 5.4 to 0.03 at alpha = 12. Three curves fall much faster, and all are below 0.001 before alpha = 9.")


@figure("n13-hbm-decay", size=(FULL * 0.95, 2.3), aspect="auto", alt=ALT)
def decay(c):
    c.axes(0, 12, -3, 0.45, xlabel=r"\alpha", ylabel="", xticks=[2, 4, 6, 8, 10, 12], yticks=[-3, -2, -1, 0],
           yticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1"], origin=(0, -3), zero="", over=0.3)
    line = [(a, (1 - a / (2 * np.e)) / np.log(10)) for a in (0, 12)]
    c.path(line, color="ink", width=1.2)
    c.label((9, (1 - 9 / (2 * np.e)) / np.log(10)), r"e \, e^{-\alpha/(2e)}", pos="above right", size="scriptsize", gap=3)
    for pts, color, dash in zip(CURVES, ("accent", "ink", "muted"), ("solid", "dashed", "solid")):
        c.path(pts, color=color, width=1.2, dash=dash)
    for i, (tex, a, pos) in enumerate(((r"\log x", 0, "right"), ("H", 0, "left"), (r"\mathrm{Haar}", 0, "left"))):
        c.label(CURVES[i][-1], tex, pos="above right" if i == 0 else "above right", size="scriptsize", gap=2)
