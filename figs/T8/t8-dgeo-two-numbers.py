"""T8, Chapter 1, fig:dgeo-two-numbers. The multiples of (sqrt 2, sqrt 3) modulo 1 for q = 1, ..., 300.

The program finds the best denominators up to 300 with exact integer square roots, checks that they are 1, 3, 7, 22, 34
and 41, and draws them as large dots.
"""

from math import isqrt

from mhb.figlib import figure

S = 10**30
R2, R3 = isqrt(2 * S * S), isqrt(3 * S * S)
PTS = {q: (q * R2 % S / S, q * R3 % S / S) for q in range(1, 301)}


def err(p):
    return max(min(t, 1 - t) for t in p)


BEST, low = [], 1.0
for q, p in PTS.items():
    if err(p) < low:
        BEST.append(q)
        low = err(p)
assert BEST == [1, 3, 7, 22, 34, 41]
POS = {1: "above", 3: "right", 7: "above", 22: "right", 34: "right", 41: "right"}

ALT = ("A unit square with 300 dots that are spread over it. Six large dots have the numbers 1, 3, 7, 22, 34 and 41. "
       "The dot 1 is far from every corner, and the dot 41 is almost at the corner at the bottom right.")


@figure("t8-dgeo-two-numbers", size=(3.3, 3.3), alt=ALT)
def plot(c):
    c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.5)
    for q in sorted(PTS.keys() - set(BEST)):
        c.point(PTS[q], color="muted", r=0.7)
    for q in BEST:
        c.point(PTS[q], color="accent", r=2.4)
        c.label(PTS[q], str(q), pos=POS[q], size="footnotesize", gap=3)
    c.label((0, 0), "0", pos="below left", size="footnotesize", gap=2)
    c.label((1, 0), "1", pos="below", size="footnotesize", gap=3)
    c.label((0, 1), "1", pos="left", size="footnotesize", gap=3)
