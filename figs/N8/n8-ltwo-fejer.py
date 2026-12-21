"""N8, Chapter 3, fig:ltwo-fejer. The L^2 errors of S_N f and of the Fejer mean sigma_N f for the square wave.

The square wave sign(theta) has |f^(n)|^2 = 4/(pi^2 n^2) for odd n and 0 otherwise, and energy 1. By Parseval
||f - S_N f||^2 = sum_{|n| > N} |f^(n)|^2 and ||f - sigma_N f||^2 = sum_{|n| <= N} (|n|/(N + 1))^2 |f^(n)|^2 +
sum_{|n| > N} |f^(n)|^2. At N = 1 these give sqrt(1 - 8/pi^2) = 0.4352 and sqrt(1 - 6/pi^2) = 0.6262. Times sqrt N
they tend to 2/pi = 0.6366 and 2 sqrt 2/pi = 0.9003. The program computes the tails exactly from
sum_{k odd} 1/k^2 = pi^2/8, checks the error of S_1 f and sigma_1 f against a midpoint rule, and checks that the
scaled errors at N = 4000 are within 0.002 of the limits.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def errors(N):
    inner = sum(1 / k ** 2 for k in range(1, N + 1, 2))
    tail = 8 / PI ** 2 * (PI ** 2 / 8 - inner)
    fej = 8 / PI ** 2 * sum((k / (N + 1)) ** 2 / k ** 2 for k in range(1, N + 1, 2))
    return math.sqrt(tail), math.sqrt(tail + fej)


s1, f1 = errors(1)
assert round(s1, 4) == 0.4352 and round(f1, 4) == 0.6262
assert abs(s1 - math.sqrt(1 - 8 / PI ** 2)) < 1e-12 and abs(f1 - math.sqrt(1 - 6 / PI ** 2)) < 1e-12
M = 20000
MID = [-PI + (i + 0.5) * 2 * PI / M for i in range(M)]
sq = [math.copysign(1.0, t) for t in MID]
S1 = [4 / PI * math.sin(t) for t in MID]
F1 = [2 / PI * math.sin(t) for t in MID]
assert abs(math.sqrt(sum((a - b) ** 2 for a, b in zip(sq, S1)) / M) - s1) < 1e-6
assert abs(math.sqrt(sum((a - b) ** 2 for a, b in zip(sq, F1)) / M) - f1) < 1e-6
LIM_S, LIM_F = 2 / PI, 2 * math.sqrt(2) / PI
assert round(LIM_S, 4) == 0.6366 and round(LIM_F, 4) == 0.9003
sN, fN = errors(4000)
assert abs(math.sqrt(4000) * sN - LIM_S) < 2e-3 and abs(math.sqrt(4000) * fN - LIM_F) < 2e-3
ERR = {N: errors(N) for N in range(1, 401)}
assert all(ERR[N][0] < ERR[N][1] for N in ERR)

ALT = ("Two panels. Left: for N from 1 to 40, dots for the error of the partial sum and circles for the error of the "
       "Fejer mean of the square wave; both fall from about 0.44 and 0.63 at N = 1 towards 0, the circles above the "
       "dots. Right: the same errors times the square root of N, for N up to 400, two curves that settle near "
       "dashed lines at 2/pi, about 0.64, and 2 sqrt 2/pi, about 0.90.")


@figure("n8-ltwo-fejer", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def fejer(left, right):
    left.axes(0, 4.1, 0, 0.7, xlabel="N", ylabel="", xticks=[0.1, 1, 2, 3, 4],
              xticklabels=["1", "10", "20", "30", "40"], yticks=[0.2, 0.4, 0.6], over=0.08, zero="")
    for N in range(1, 41):
        left.point((N / 10, ERR[N][0]), r=1.0, color="series1")
        left.point((N / 10, ERR[N][1]), r=1.1, color="series2", hollow=True)
    left.label((1.2, ERR[12][1]), r"\sigma_N f", pos="above right", size="scriptsize", color="series2", gap=3)
    left.label((1.2, ERR[12][0]), r"S_N f", pos="below left", size="scriptsize", color="series1", gap=3)
    left.caption = r"$\lVert f - S_N f \rVert_2$, $\lVert f - \sigma_N f \rVert_2$"
    right.axes(0, 4.05, 0, 1.05, xlabel="N", ylabel="", xticks=[1, 2, 3, 4],
               xticklabels=["100", "200", "300", "400"], yticks=[LIM_S, LIM_F],
               yticklabels=[r"\tfrac{2}{\pi}", r"\tfrac{2\sqrt2}{\pi}"], over=0.1, zero="")
    for lim in (LIM_S, LIM_F):
        right.segment((0, lim), (4.05, lim), color="muted", width=0.7, dash="dashed")
    right.polyline([(N / 100, math.sqrt(N) * ERR[N][0]) for N in range(1, 401, 2)], color="series1", width=0.8)
    right.polyline([(N / 100, math.sqrt(N) * ERR[N][1]) for N in range(1, 401)], color="series2", width=0.8,
                   dash="dashed")
    right.caption = r"$\sqrt N$ times the errors"
