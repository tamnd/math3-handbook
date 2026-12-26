"""F9, Chapter 9, fig:itma-bookkeeping. The first 25 turns of the bookkeeping function, in a 5 x 5 square."""

import math

from mhb.figlib import FULL, figure, tint

N = 5


def task(t):
    m = math.isqrt(t)
    j = t - m * m
    return (j, m) if j <= m else (m, 2 * m - j)


TURN = {task(t): t for t in range(N * N)}
assert len(TURN) == N * N and all(max(k) < N for k in TURN)
assert all(t >= b for (b, g), t in TURN.items())                             # the caption: never smaller than beta
assert [TURN[4, g] for g in range(N)] == [24, 23, 22, 21, 20]

ALT = ("A square of five rows and five columns with the numbers 0 to 24. The rows have the labels beta = 0 to 4 and the "
       "columns the labels gamma = 0 to 4. The numbers in the first row are 0, 1, 4, 9, 16 and in the first column 0, "
       "3, 8, 15, 24. Four bent arrows show the walk: each goes down a column to the diagonal and then left to the "
       "first column.")


@figure("f9-itma-bookkeeping", size=(FULL * 0.62, 2.9), alt=ALT)
def bookkeeping(c):
    for k in range(N + 1):
        c.segment((-0.5, 0.5 - k), (N - 0.5, 0.5 - k), color="muted", width=0.4)
        c.segment((k - 0.5, 0.5), (k - 0.5, 0.5 - N), color="muted", width=0.4)
    for m in range(1, N):
        c.polyline([(m + 0.27, 0.28), (m + 0.27, -m - 0.27), (-0.3, -m - 0.27)], color="accent", width=1.0, arrow="->")
    for (b, g), t in TURN.items():
        c.label((g, -b), str(t), pos="center", size="footnotesize")
    for k in range(N):
        c.label((k, 0.62), rf"\gamma = {k}", pos="above", size="scriptsize")
        c.label((-0.6, -k), rf"\beta = {k}", pos="left", size="scriptsize")
