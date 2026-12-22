"""A10, Chapter 10, fig:grss-opening. Functions on six points: all, invariant under C_3, and invariant under S_3."""

from itertools import permutations
from math import cos, pi, sin

from mhb.figlib import FULL, figure

G = sorted(permutations(range(3)))


def mul(a, b):
    return tuple(a[b[i]] for i in range(3))


def even(g):
    return sum(g[i] > g[j] for i in range(3) for j in range(i + 1, 3)) % 2 == 0


def orbits(group):
    return sorted({frozenset(mul(h, x) for h in group) for x in G}, key=sorted)


N = [g for g in G if even(g)]
assert [len(orbits(h)) for h in ([(0, 1, 2)], N, G)] == [6, 2, 1]
assert all(len(o) == 3 and all(any(mul(h, x) == y for h in N) for x in o for y in o) for o in orbits(N))

ALT = ("Three panels, each with six points at the corners of two triangles. Left, with the title A: the points have the six "
       "different values a, b, c, d, e and f. Middle, with the title A to the power C 3: a circular arrow turns each "
       "triangle, all corners of the first triangle have the value a and all corners of the second have the value b. "
       "Right, with the title A to the power S 3: a double arrow joins the two triangles, and all six points have the "
       "value a.")
VALUES = ("abcdef", "aaabbb", "aaaaaa")
TITLES = ("A", "A^{C_3}", "A^{S_3} = (A^{C_3})^{C_2}")


@figure("a10-grss-opening", size=(FULL, 1.75), alt=ALT)
def opening(c):
    for k in range(3):
        for t in range(2):
            ox, oy = 4.7 * k + 2.1 * t, 0.0
            P = [(ox + 0.62 * cos(pi / 2 + 2 * pi * i / 3), oy + 0.62 * sin(pi / 2 + 2 * pi * i / 3)) for i in range(3)]
            c.polygon(P, color="muted", width=0.7)
            for i, p in enumerate(P):
                c.point(p, VALUES[k][3 * t + i], pos=90 + 120 * i, r=2.2, size="small",
                        color="accent" if VALUES[k][3 * t + i] == "a" and k else "ink")
            if k == 1:
                pts = [(ox + 0.2 * cos(s * pi / 14), oy + 0.2 * sin(s * pi / 14)) for s in range(0, 23)]
                c.path(pts, color="accent", width=0.9, arrow="->")
        if k == 2:
            c.arrow((4.7 * k + 0.62, 0.35), (4.7 * k + 1.48, 0.35), color="accent", width=0.9, both=True)
        c.label((4.7 * k + 1.05, -1.25), TITLES[k], pos="center", size="small")
    for k in range(2):
        c.arrow((4.7 * k + 3.15, 0), (4.7 * k + 3.6, 0), color="muted", width=0.8)
