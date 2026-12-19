"""N10, Chapter 11, fig:erg-recurrence. An orbit of a rotation of the torus comes back near its start.

The map is (x, y) -> (x + alpha, y + beta) mod 1 with alpha = sqrt 2 - 1 and beta = sqrt 3 - 1, from (0, 0). The
torus is drawn as the square (-1/2, 1/2]^2, with the start at the centre. The left panel draws the first 50 points
and marks the closest returns so far: the n at which the distance to the start is less than at every earlier step.
The right panel zooms on the square of side 0.06 about the start and draws the points within it for n <= 5000.
The program checks the record times 1, 3, 7, 19, 22, 34, 41, 1183, 1463, 2646, 4109 up to n = 5000 and the record
distances 0.0223 at n = 41 and 0.0048 at n = 4109.
"""

import math

from mhb.figlib import FULL, figure, style

A, B = math.sqrt(2) - 1, math.sqrt(3) - 1


def wrap(t):
    t %= 1.0
    return t - 1 if t > 0.5 else t


PTS = [(wrap(n * A), wrap(n * B)) for n in range(5001)]
DIST = [math.hypot(*p) for p in PTS]
REC, best = [], 9.0
for n in range(1, 5001):
    if DIST[n] < best:
        best = DIST[n]
        REC.append(n)
assert REC == [1, 3, 7, 19, 22, 34, 41, 1183, 1463, 2646, 4109]
assert abs(DIST[41] - 0.0223) < 5e-5 and abs(DIST[4109] - 0.0048) < 5e-5
W = 0.03
NEAR = [n for n in range(1, 5001) if abs(PTS[n][0]) < W and abs(PTS[n][1]) < W]
assert set(REC[6:]) <= set(NEAR)

ALT = ("Two squares. Left: the unit square with the start at its centre and fifty scattered small dots; the dots "
       "numbered 1, 3, 7, 19, 22, 34 and 41 come ever closer to the centre, 41 almost on it. Right: a small square "
       "about the start, with sixteen dots for the returns into it up to n = 5000; the five closest returns so far, 41, 1183, 1463, 2646 and 4109, are numbered.")


@figure("n10-erg-recurrence", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def recurrence(a, b):
    a.view(-0.58, 0.58, -0.58, 0.58)
    a.path([(-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5)], color="muted", closed=True, width=style.AXIS)
    for n in range(1, 51):
        a.point(PTS[n], color="ink", r=1.0)
    for n in REC[:7]:
        a.point(PTS[n], color="accent", r=1.7)
        a.label(PTS[n], str(n), pos="above right", size="footnotesize", gap=2)
    a.point((0, 0), r=2.0, hollow=True)
    a.caption = "$n \\le 50$"
    b.view(-1.15 * W, 1.15 * W, -1.15 * W, 1.15 * W)
    b.path([(-W, -W), (W, -W), (W, W), (-W, W)], color="muted", closed=True, width=style.AXIS)
    for n in NEAR:
        b.point(PTS[n], color="accent" if n in REC else "ink", r=1.7 if n in REC else 1.2)
        if n in REC:
            b.label(PTS[n], str(n), pos="above right", size="footnotesize", gap=2)
    b.point((0, 0), r=2.0, hollow=True)
    b.caption = "$n \\le 5000$, near the start"
