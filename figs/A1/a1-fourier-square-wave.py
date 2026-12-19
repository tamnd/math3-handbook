"""A1, Chapter 11, fig:fourier-square-wave. Partial Fourier sums of a sampled square wave.

The method: the square wave is 1 on (0, pi), -1 on (pi, 2 pi) and 0 at 0 and pi. The program samples it at N = 32
equally spaced points t_k = 2 pi k / N and computes the discrete Fourier coefficients of prop:discrete-fourier,
a_j = (2/N) sum f(t_k) cos(j t_k) and b_j = (2/N) sum f(t_k) sin(j t_k). It checks that every a_j and every b_j with an
even j is 0 (up to round-off), that b_1, b_3 and b_5 are within 10 percent below the values 4/(pi j) of the integral
formulas, and that the sum of the squared residuals at the samples falls as more terms enter. The panels draw the
trigonometric sums with the terms up to sin t, up to sin 3t and up to sin 7t, as functions of t, over the samples.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 32
TK = 2 * np.pi * np.arange(N) / N
F = np.sign(np.sin(TK))
F[np.abs(np.sin(TK)) < 1e-12] = 0.0
A = [2 / N * float(F @ np.cos(j * TK)) for j in range(N // 2)]
B = [2 / N * float(F @ np.sin(j * TK)) for j in range(N // 2)]
assert max(abs(a) for a in A) < 1e-12 and max(abs(B[j]) for j in range(0, N // 2, 2)) < 1e-12
for j in (1, 3, 5):
    assert 0.9 < B[j] / (4 / (math.pi * j)) < 1
ORDERS = (1, 3, 7)


def partial(n):
    return lambda t: sum(B[j] * math.sin(j * t) for j in range(1, n + 1))


SSE = []
for n in ORDERS:
    s = partial(n)
    SSE.append(float(sum((F[k] - s(TK[k])) ** 2 for k in range(N))))
assert SSE[0] > SSE[1] > SSE[2]
ALT = ("Three panels with the same 32 dots of a square wave: up at 1 for the first half period and down at -1 for the "
       "second. A smooth curve through each panel is a partial Fourier sum: one sine wave on the left, two sines in the "
       "middle, four sines on the right, which follows the jumps more and more closely.")


def panel(c, n):
    c.axes(0, 2 * math.pi + 0.7, -1.5, 1.5, xlabel="", ylabel="", xticks=[math.pi, 2 * math.pi], yticks=[-1, 1],
           xticklabels=["", ""])
    # the curve falls through pi and rises through 2 pi, so each tick label sits on the side the curve leaves free
    c.label((math.pi, 0), r"\pi", pos="below left", size="footnotesize", gap=2.0)
    c.label((2 * math.pi, 0), r"2\pi", pos="below right", size="footnotesize", gap=2.0)
    c.label((2 * math.pi + 0.7 + 0.35, 0), "t", pos="right", gap=2)
    c.function(partial(n), 0, 2 * math.pi, n=400)
    c.points([(t, f) for t, f in zip(TK, F, strict=True)], r=1.1)
    c.text((math.pi, -2.0), rf"terms up to $\sin {n if n > 1 else ''}t$", size="footnotesize")


@figure("a1-fourier-square-wave", size=(FULL, 1.9), panels=3, aspect="auto", alt=ALT)
def square_wave(a, b, c):
    for canvas, n in zip((a, b, c), ORDERS, strict=True):
        panel(canvas, n)
