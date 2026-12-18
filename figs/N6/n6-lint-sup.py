"""N6, Chapter 5, fig:lint-sup. Staircases rise under a graph, and their integrals rise to the area.

The function is f(x) = 1 + sin(3x)/2 + x/4 on [0, 3], and phi_n = min(n, 2^-n floor(2^n f)). The three staircases
are drawn on top of each other, phi_3 first and darkest, so that the band between phi_(n-1) and phi_n shows in
the shade of phi_n. The program checks phi_1 <= phi_2 <= phi_3 <= f on the grid and the integrals 2.77, 4.07,
4.27 and the area 4.44 that the caption quotes.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return 1 + math.sin(3 * x) / 2 + x / 4


def stair(y, n):
    return float(n) if y >= n else math.floor(y * 2 ** n) / 2 ** n


M = 6000
XS = [3 * i / M for i in range(M + 1)]
MID = [3 * (i + 0.5) / M for i in range(M)]
for x in MID:
    v = [stair(f(x), n) for n in (1, 2, 3)]
    assert v[0] <= v[1] <= v[2] <= f(x)
INT = {n: sum(stair(f(x), n) for x in MID) * 3 / M for n in (1, 2, 3)}
for n, want in zip((1, 2, 3), (2.77, 4.07, 4.27)):
    assert abs(INT[n] - want) < 0.006, INT
assert abs(sum(f(x) for x in MID) * 3 / M - 4.44) < 0.006


def steps(n):
    pts = [(0.0, 0.0)]
    i = 0
    while i < M:
        v = stair(f(MID[i]), n)
        j = i
        while j + 1 < M and stair(f(MID[j + 1]), n) == v:
            j += 1
        pts += [(XS[i], v), (XS[j + 1], v)]
        i = j + 1
    return pts + [(3.0, 0.0)]


ALT = ("A wavy graph over the interval from 0 to 3. Under it are three shaded staircases on top of each other. "
       "The lowest and lightest has steps of height 1/2 and is cut off at 1, the next has steps of height 1/4, and "
       "the darkest has steps of height 1/8 and comes closest to the graph.")


@figure("n6-lint-sup", size=(FULL * 0.8, 2.4), aspect="auto", alt=ALT)
def sup(p):
    p.axes(0, 3.1, 0, 2.3, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[1, 2], over=0.2)
    for n, k in ((3, 0.45), (2, 0.65), (1, 0.85)):
        p.region(steps(n), color="accent", k=k, edge="accent", width=0.4)
    p.function(f, 0, 3, n=300, color="ink", width=1.2)
    p.label((0.55, 0.5), r"\varphi_1", pos="center", size="footnotesize")
    p.label((1.6, 1.15), r"\varphi_2", pos="center", size="footnotesize")
    p.label((2.85, f(2.85)), "f", pos="above", size="footnotesize")
