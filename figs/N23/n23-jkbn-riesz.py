"""N23, Chapter 13, fig:jkbn-riesz. The factors (-1)^(k+1) w_k at the distances t_k in the formula of M. Riesz for n = 4.

The program checks that the absolute values add up to 4, that the formula gives the derivative of cos(jt) and sin(jt) for j <= 4, and the
symmetry of the factors.
"""

import math

from mhb.figlib import figure

N = 4
TS = [(2 * k - 1) * math.pi / (2 * N) for k in range(1, 2 * N + 1)]
CS = [(-1) ** (k + 1) / (4 * N * math.sin(t / 2) ** 2) for k, t in enumerate(TS, 1)]

assert abs(sum(abs(c) for c in CS) - N) < 1e-12
assert all(abs(CS[k] + CS[2 * N - 1 - k]) < 1e-12 for k in range(N))
for _j in range(N + 1):
    for _t in (0.3, 1.7):
        assert abs(sum(c * math.cos(_j * (_t + t)) for c, t in zip(CS, TS)) + _j * math.sin(_j * _t)) < 1e-12
        assert abs(sum(c * math.sin(_j * (_t + t)) for c, t in zip(CS, TS)) - _j * math.cos(_j * _t)) < 1e-12

ALT = ("Eight vertical bars with dots at their ends over the distance from 0 to 2 pi, at equal steps. The first bar goes up to 1.64 "
       "and the last one down to minus 1.64. The six bars between them are short, with heights of at most 0.2, and go down and up by "
       "turns.")


@figure("n23-jkbn-riesz", size=(4.77, 2.3), aspect="auto", alt=ALT)
def riesz(c):
    P = math.pi
    c.axes(0, 6.4, -1.9, 1.85, xlabel="", ylabel="", yticks=[-1, 0, 1], over=0.12, zero="", origin=(0, -1.9),
           xticks=[0, P / 2, P, 3 * P / 2, 2 * P], xticklabels=["0", r"\tfrac{\pi}{2}", r"\pi", r"\tfrac{3\pi}{2}", r"2\pi"])
    c.segment((0, 0), (6.4, 0), color="muted", width=0.4)
    for t, y in zip(TS, CS):
        c.segment((t, 0), (t, y), color="series1", width=1.3)
        c.point((t, y), color="series1", r=2.0)
