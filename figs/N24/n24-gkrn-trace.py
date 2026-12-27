"""N24, Chapter 11, fig:gkrn-trace. The terms k a_k c_{-k} for a = z exp(4/(5z) - 9z/10) and c = 1/a, k = -6, ..., 6.

The coefficients come from a discrete Fourier transform with 512 points. The program checks the sum of the bars against 1,
the winding number of a, and against the two traces 0.0944274 and 1.0944274 of the text.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

M = 512
Z = np.exp(2j * math.pi * np.arange(M) / M)
A = Z * np.exp(0.8 / Z - 0.9 * Z)
ak = np.fft.fft(A) / M
ck = np.fft.fft(1 / A) / M
TERM = {k: k * ak[k] * ck[-k] for k in range(-60, 61)}
assert max(abs(t.imag) for t in TERM.values()) < 1e-12
TERM = {k: t.real for k, t in TERM.items()}
UP = sum(t for k, t in TERM.items() if k > 0)
DOWN = sum(t for k, t in TERM.items() if k < 0)
assert abs(UP - 1.0944274) < 5e-8 and abs(DOWN + 0.0944274) < 5e-8 and abs(UP + DOWN - 1) < 1e-12
_w = np.append(A, A[0])
assert abs(np.angle(_w[1:] / _w[:-1]).sum() / (2 * math.pi) - 1) < 1e-9
KS = range(-6, 7)
assert max(abs(TERM[k]) for k in TERM if abs(k) > 6) < 2e-4

ALT = ("A bar chart over k from -6 to 6. The bars for k = 1, 2, 3 are 0.160, 0.667 and 0.237, and the bar for k = 4 is 0.029. "
       "The bars for k = -1 and -2 go down, with the values -0.079 and -0.014. The other bars are almost too small to see.")


@figure("n24-gkrn-trace", size=(FULL * 0.8, 2.2), aspect="auto", alt=ALT)
def bars(c):
    c.view(-7, 7.4, -0.2, 0.8)
    c.arrow((-6.8, 0), (7.0, 0), color="ink", width=0.7)
    c.label((7.0, 0), "k", pos="right", size="footnotesize", gap=2)
    for k in KS:
        h = TERM[k]
        color = "series1" if k > 0 else "series2"
        if abs(h) > 5e-4:
            c.polygon([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, h), (k - 0.35, h)], fill=color, color=color, width=0.3)
        if abs(h) > 0.01:
            c.label((k, h), f"{h:.3f}", pos="above" if h > 0 else "below", size="scriptsize", gap=2)
        c.label((k, 0), str(k), pos="below" if k >= 0 else "above", size="scriptsize", gap=3)
    c.text((3.7, 0.52), f"$k \\geq 1$: sum {UP:.4f}", pos="right", size="scriptsize", color="series1", gap=0)
    c.text((-6.8, 0.3), f"$k \\leq -1$: sum ${DOWN:.4f}$", pos="right", size="scriptsize", color="series2", gap=0)
