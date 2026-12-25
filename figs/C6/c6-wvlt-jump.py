"""C6, Chapter 7, fig:wvlt-jump. The coefficients of a function with a jump, for the wavelet with four taps.

The function is sin(2 pi x), plus 1 for x >= 3/10. The program computes the coefficients on [0, 1] from 2^20 samples.
For each scale j = 3, ..., 11 it takes the largest one among the three wavelets that meet the jump, and the largest
one among the others that do not cross the ends. It checks that the first is at most 0.33 * 2^(-j/2), and that the
second is within one percent of (sqrt 3/16) 4 pi^2 2^(-5j/2) from j = 6 on. At j = 10 the two are 4.4e-3 and 1.3e-7.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R, J, JUMP = math.sqrt(3), 20, 0.3
H = np.array([1 + R, 3 + R, 3 - R, 1 - R]) / (4 * math.sqrt(2))
G = [(-1) ** (n % 2) * H[1 - n] for n in range(-2, 2)]


def f(x):
    return np.sin(2 * np.pi * x) + (x >= JUMP)


a = f((np.arange(2 ** J) + H @ np.arange(4) / math.sqrt(2)) / 2 ** J) * 2 ** (-J / 2)
AT, OFF = {}, {}
for j in range(J - 1, 2, -1):
    k = np.arange(2 ** j)
    d = abs(sum(G[n + 2] * a[(2 * k + n) % len(a)] for n in range(-2, 2)))
    a = sum(H[n] * a[(2 * k + n) % len(a)] for n in range(4))
    lo, hi = (k - 1) / 2 ** j, (k + 2) / 2 ** j
    near = (lo < JUMP) & (hi > JUMP)
    assert near.sum() == 3
    AT[j], OFF[j] = d[near].max(), d[~near & (lo >= 0) & (hi <= 1)].max()
JS = range(3, 12)
C = R / 16 * 4 * math.pi ** 2
assert abs(C - 4.274) < 1e-3
assert all(0.325 / 4 < AT[j] * 2 ** (j / 2) < 0.33 for j in JS)
assert all(abs(OFF[j] * 2 ** (2.5 * j) / C - 1) < 0.01 for j in JS if j > 5), [OFF[j] * 2 ** (2.5 * j) for j in JS]
assert abs(AT[10] - 4.4e-3) < 5e-5 and abs(OFF[10] - 1.3e-7) < 5e-9 and AT[10] / OFF[10] > 30000

ALT = ("Left: one wave of the sine over [0, 1] that jumps up by 1 at x = 0.3. Right: two rows of points over the "
       "scales 3 to 11, on a scale of powers of 2. The upper points fall slowly, close to a line that loses half a "
       "power of 2 per scale. The lower points lie on a line that loses 5/2 powers per scale.")


@figure("c6-wvlt-jump", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def jump(p, q):
    p.axes(0, 1, 0, 2, xlabel="x", ylabel="", xticks=[0.3, 1], yticks=[1, 2], over=0.09)
    p.function(lambda x: float(f(x)), 0, JUMP - 1e-9, color="accent", width=1.2)
    p.function(lambda x: float(f(x)), JUMP, 1, color="accent", width=1.2)
    p.segment((JUMP, f(JUMP) - 1), (JUMP, f(JUMP)), color="accent", width=0.5, dash="dotted")
    q.axes(2, 12, -28, 0, xlabel="j", ylabel="", xticks=[4, 6, 8, 10, 12], yticks=[-20, -10, 0], zero="",
           yticklabels=["2^{-20}", "2^{-10}", "1"], origin=(2, -28), over=0.8)
    q.segment((3, math.log2(0.325) - 1.5), (11.5, math.log2(0.325) - 5.75), color="muted", width=0.6)
    q.segment((3, math.log2(C) - 7.5), (11.5, math.log2(C) - 28.75), color="muted", width=0.6)
    for j in JS:
        q.point((j, math.log2(AT[j])), color="accent", r=1.7)
        q.point((j, math.log2(OFF[j])), color="ink", r=1.7)
    q.label((9.5, -6), r"-\tfrac12", pos="above", size="footnotesize", gap=4)
    q.label((8, -18), r"-\tfrac52", pos="above right", size="footnotesize", gap=3)
