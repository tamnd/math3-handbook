"""S22, Chapter 3, fig:sdv-units.

Three dot plots: the list x = 1, 2, 4, 7, 11 (mean 5, SD 3.63), the list x + 5 (mean 10, SD 3.63) and the list 2x
(mean 10, SD 7.27). Under each list a bar marks the mean plus and minus one SD. Adding 5 moves the list and keeps the
SD; doubling the list doubles the SD.
"""
from math import sqrt

from mhb.figlib import FULL, figure

X = [1, 2, 4, 7, 11]


def ms(L):
    m = sum(L) / len(L)
    return m, sqrt(sum((x - m) ** 2 for x in L) / len(L))


ROWS = [("x", X), ("x + 5", [x + 5 for x in X]), ("2x", [2 * x for x in X])]
S = [ms(L) for _, L in ROWS]
assert S[0][0] == 5 and S[1][0] == 10 and S[2][0] == 10
assert abs(S[0][1] - S[1][1]) < 1e-12 and abs(S[2][1] - 2 * S[0][1]) < 1e-12 and abs(S[2][1] - 7.266) < 1e-3


@figure("s22-sdv-units", size=(FULL, 1.9), aspect="auto", alt="Three dot plots on one scale from 0 to 23. The top row is 1, 2, 4, 7, 11 with mean 5 and a bar from 1.4 to 8.6. The middle row is the same list moved 5 to the right, with mean 10 and a bar of the same length. The bottom row is the list doubled, 2 to 22, with mean 10 and a bar twice as long.")
def units(c):
    c.segment((0, 0), (23, 0), color="muted", width=0.5)
    for t in range(0, 24, 2):
        c.tick((t, 0), (0, 1))
        c.label((t, 0), str(t), pos="below", size="footnotesize", gap=2.6)
    for k, ((name, L), (m, s)) in enumerate(zip(ROWS, S)):
        y = 3 - k
        for x in L:
            c.point((x, y), color="accent")
        c.segment((m - s, y - 0.35), (m + s, y - 0.35), color="ink", width=1.2)
        c.point((m, y - 0.35), color="ink", hollow=True)
        c.label((-0.3, y), name, pos="left", size="footnotesize")
        c.text((m + s, y - 0.35), f"SD {s:.2f}", pos="right", size="scriptsize")
