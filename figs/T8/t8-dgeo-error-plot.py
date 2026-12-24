"""T8, Chapter 1, fig:dgeo-error-plot. The product of sqrt q and the error E(q) of sqrt 2 and sqrt 3, for q <= 5000.

The program computes E(q) with integer square roots of 30 digits, finds the best denominators, and checks that they are
the ten of the table in Section 1.1 and that each of them is below the line of height 1.
"""

import math

from mhb.figlib import FULL, figure

S = 10**30
R2, R3 = math.isqrt(2 * S * S), math.isqrt(3 * S * S)


def err(q):
    return max(min(t, S - t) for t in (q * R2 % S, q * R3 % S)) / S


E = {q: err(q) for q in range(1, 5001)}
BEST, low = [], 1.0
for q, e in E.items():
    if e < low:
        BEST.append(q)
        low = e
assert BEST == [1, 3, 7, 22, 34, 41, 1183, 1463, 2646, 4109]
assert all(math.sqrt(q) * E[q] < 1 for q in BEST)
PTS = {q: (math.log10(q), math.sqrt(q) * e) for q, e in E.items() if math.sqrt(q) * e <= 2}

ALT = ("A plot with q from 1 to 5000 on a logarithmic axis and the product of the square root of q and the error on "
       "the vertical axis, up to 2. About a hundred dots are spread over the plot. Ten large dots are the best "
       "denominators. All of them are below a horizontal line of height 1, and the last one is near 0.2.")


@figure("t8-dgeo-error-plot", size=(FULL, 2.7), alt=ALT, aspect="auto")
def plot(c):
    c.axes(0, 3.75, 0, 2, xlabel="q", ylabel=r"\sqrt q\,E(q)", xticks=[0, 1, 2, 3],
           xticklabels=["1", "10", "100", "1000"], yticks=[0, 1, 2], over=0.12)
    c.segment((0, 1), (3.75, 1), color="muted", width=0.6, dash="dashed")
    for q in sorted(PTS.keys() - set(BEST)):
        c.point(PTS[q], color="muted", r=1.0)
    for q in BEST:
        c.point(PTS[q], color="accent", r=2.3)
    for q in (1, 3, 7, 41, 4109):
        c.label(PTS[q], str(q), pos="right" if q in (1, 41) else "below", size="footnotesize", gap=4, halo=True)
