"""C6, Chapter 6, fig:tfrq-overlap. Hann windows that overlap, their sum and the sum of their squares.

w[n] = 1/2 - 1/2 cos(2 pi n/64) for 0 <= n < 64, moved by multiples of 16. The program checks that where four windows
overlap (48 <= n < 112 for the windows m = 0, ..., 6) the sum is 2 and the sum of the squares is 3/2.
"""

import math

from mhb.figlib import FULL, figure

N, H, M = 64, 16, 7


def w(n):
    return 0.5 - 0.5 * math.cos(2 * math.pi * n / N) if 0 <= n < N else 0.0


END = (M - 1) * H + N
SUM = [sum(w(n - m * H) for m in range(M)) for n in range(END + 1)]
SQ = [sum(w(n - m * H) ** 2 for m in range(M)) for n in range(END + 1)]
assert END == 160
for i in range(N - H, END - N + H + 1):
    assert abs(SUM[i] - 2) < 1e-12 and abs(SQ[i] - 1.5) < 1e-12

ALT = ("Seven thin bumps of height 1, each 64 samples long and moved by 16 samples. A thick line, their sum, rises "
       "from 0 to 2 at n = 48, stays at 2 up to n = 112, and falls back to 0. A dashed line, the sum of the squares, "
       "is constant with the value 3/2 on the same interval.")


@figure("c6-tfrq-overlap", size=(FULL * 0.95, 1.75), aspect="auto", alt=ALT)
def overlap(c):
    u = 40  # the units of the y axis for the value 1
    c.axes(0, END, 0, 2 * u, xlabel="n", ylabel="", xticks=[0, 16, 48, 64, 112, 160], yticks=[0, u, 1.5 * u, 2 * u],
           yticklabels=["0", "1", r"\tfrac32", "2"], over=5)
    for m in range(M):
        c.polyline([(m * H + n, u * w(n)) for n in range(N + 1)], color="muted", width=0.6)
    c.polyline([(n, u * v) for n, v in enumerate(SQ)], color="ink", width=0.9, dash="dashed")
    c.polyline([(n, u * v) for n, v in enumerate(SUM)], color="accent", width=1.4)
    c.label((130, u * SUM[130]), r"\sum_m w[n - mH]", pos="right", size="scriptsize", gap=4)
