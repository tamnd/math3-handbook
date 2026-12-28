"""G14, Chapter 1, fig:shfc-torsor. Local solutions on a ring, and a torsor under Z/2 on two curves.

The program checks that the differences on the overlaps form a cocycle, and that the double cover on the right has one
piece: a walk along the first curve and back along the second changes the copy.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

T = {1: 0, 2: 5, 3: 2}
C = {(i, j): T[j] - T[i] for i in T for j in T}
assert all(C[i, j] + C[j, k] == C[i, k] for i in T for j in T for k in T)
GLUE = {"P": 0, "Q": 1}                               # which copies meet: the same order at P, crossed at Q
assert (0 + GLUE["Q"] + GLUE["P"]) % 2 == 1

ALT = ("Left: a circle, and around it three long arcs with the names t_1, t_2 and t_3. Each two arcs overlap in a "
       "short part, and there the circle is thick and has the name of the difference c_ij. Right: below, two curves C_1 "
       "and C_2 that meet in the points P and Q. Above, two copies of each curve. The copies of C_1 are two parallel "
       "arcs. The copies of C_2 start at the same points over P and cross each other before they end over Q. "
       "Dots mark the common points over P and over Q.")
CENTER = {1: 90, 2: 210, 3: 330}
HALF = 78                                             # half the angle of an open set, in degrees
RAD = {1: 1.5, 2: 1.66, 3: 1.82}


def ring(r, a, b, n=60):
    return [(r * cos(pi * (a + (b - a) * k / n) / 180), r * sin(pi * (a + (b - a) * k / n) / 180)) for k in range(n + 1)]


def step(t):
    s = min(1.0, max(0.0, (t - 0.5) / 0.5))
    return s * s * (3 - 2 * s)


@figure("g14-shfc-torsor", size=(FULL, 2.15), alt=ALT)
def torsor(c):
    c.circle((0, 0), 1.3, color="ink", width=0.8)
    for i, m in CENTER.items():
        c.curve(ring(RAD[i], m - HALF, m + HALF), color="series1" if i == 1 else "series2" if i == 2 else "series3", width=1.6)
        c.label(ring(RAD[i] + 0.36, m, m, 1)[0], f"t_{i}", pos="center")
    for i, j in ((1, 2), (2, 3), (1, 3)):
        m = 150 if (i, j) == (1, 2) else 270 if (i, j) == (2, 3) else 30
        c.curve(ring(1.3, m - (HALF - 60), m + (HALF - 60)), color="ink", width=2.4)
        c.label(ring(0.86, m, m, 1)[0], f"c_{{{i}{j}}}", pos="center", size="footnotesize")
    x0, w, low, high, n = 5.0, 5.6, 0.0, 1.55, 80
    base = -1.35
    ts = [k / n for k in range(n + 1)]
    bend = [0.42 * sin(pi * t) for t in ts]
    c.curve([(x0 + w * t, base + b) for t, b in zip(ts, bend)], color="ink", width=1.3)
    c.curve([(x0 + w * t, base - b) for t, b in zip(ts, bend)], color="series1", width=1.3)
    for h in (low, high):
        c.curve([(x0 + w * t, h + b) for t, b in zip(ts, bend)], color="ink", width=1.3)
        other = low + high - h
        c.curve([(x0 + w * t, h + (other - h) * step(t) - b) for t, b in zip(ts, bend)], color="series1", width=1.3)
    for x, name, pos in ((x0, "P", "left"), (x0 + w, "Q", "right")):
        c.segment((x, base), (x, high), color="light", width=0.6)
        c.point((x, base), name, pos=pos)
        for h in (low, high):
            c.point((x, h))
    c.label((x0 + w / 2, base + 0.42), "C_1", pos="above", size="footnotesize")
    c.label((x0 + w / 2, base - 0.42), "C_2", pos="below", color="series1", size="footnotesize")
