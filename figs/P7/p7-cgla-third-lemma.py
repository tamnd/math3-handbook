"""P7, Chapter 10, fig:cgla-third-lemma. For 300 samples of 100 values from N(0, 1): the centered share of positive values and the
logarithm of the likelihood ratio of N(1/10, 1) to N(0, 1), first with equal weights, then with the ratio as the area of the point.
"""

from math import exp, sqrt
from random import Random

from mhb.figlib import FULL, LABEL, figure, tint

N, REPS, H = 100, 300, 1.0
rng = Random(10)
PTS = []
for _ in range(REPS):
    xs = [rng.gauss(0, 1) for _ in range(N)]
    share = sum(x > 0 for x in xs) / N
    PTS.append((sqrt(N) * (share - 0.5), H * sum(xs) / sqrt(N) - H * H / 2))
W = [exp(y) for _, y in PTS]


def center(weights):
    s = sum(weights)
    return tuple(sum(w * p[i] for w, p in zip(weights, PTS)) / s for i in (0, 1))


PLAIN, MOVED = center([1.0] * REPS), center(W)
assert abs(PLAIN[0]) < 0.05 and abs(PLAIN[1] + 0.5) < 0.08
assert abs(MOVED[0] - 0.399) < 0.05 and abs(MOVED[1] - 0.5) < 0.12
X0, X1, Y0, Y1 = -1.7, 1.9, -3.7, 3.2
assert all(X0 < x < X1 and Y0 < y < Y1 for x, y in PTS)
SMALL = 1.05

ALT = ("Two clouds of the same 300 points around a rising line, with a cross at the center. (a) All points have the same size, and the "
       "cross is near 0 on the horizontal axis and below 0 on the vertical one. (b) The points at the upper right are large and those at the lower "
       "left are tiny. The cross is farther to the right and higher.")


def cross(c, p):
    c.segment((p[0] - 0.22, p[1]), (p[0] + 0.22, p[1]), color="accent", width=1.8, layer=LABEL)
    c.segment((p[0], p[1] - 0.42), (p[0], p[1] + 0.42), color="accent", width=1.8, layer=LABEL)


@figure("p7-cgla-third-lemma", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def third_lemma(a, b):
    for c in (a, b):
        c.axes(X0, X1, Y0, Y1, xlabel="", ylabel="", xticks=[-1, 0, 1], yticks=[-2, 0, 2], over=0.1, zero="", origin=(X0, Y0))
    a.scatter(PTS, color=tint("ink", 0.45), r=SMALL)
    for p, w in sorted(zip(PTS, W), key=lambda t: -t[1]):
        b.scatter([p], color=tint("ink", 0.45), r=SMALL * sqrt(w))
    cross(a, PLAIN)
    cross(b, MOVED)
