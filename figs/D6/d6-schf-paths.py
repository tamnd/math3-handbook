"""D6, Chapter 4, fig:schf-paths. The tableau of shape (3, 2)/(1) with rows 1 2 and 2 3 as two lattice paths.

The program turns row i of the tableau into a path from (mu_i - i, 1) to (lambda_i - i, 3): at height v it takes one
step east for each entry v, then one step north. It checks the end points, that the product of the weights of the
east steps is x1 x2^2 x3, and that the two paths have no common point.
"""

from collections import Counter

from mhb.figlib import FULL, figure, style

LAM, MU, N = (3, 2), (1, 0), 3
ROWS = [[1, 2], [2, 3]]


def path(i):
    z, pts, east = MU[i] - (i + 1), [], []
    for v in range(1, N + 1):
        pts.append((z, v))
        for _ in range(ROWS[i].count(v)):
            east.append(((z, v), (z + 1, v)))
            z += 1
            pts.append((z, v))
    return pts, east


P = [path(0), path(1)]
assert P[0][0][0] == (0, 1) and P[0][0][-1] == (2, 3) and P[1][0][0] == (-2, 1) and P[1][0][-1] == (0, 3)
assert Counter(v for _, e in P for (_, v), _ in e) == Counter({1: 1, 2: 2, 3: 1})
assert not set(P[0][0]) & set(P[1][0])

U = 0.62
ZS = range(-3, 4)

ALT = ("A grid of dots with columns z = -3 to 3 and heights 1, 2, 3. Path P1 starts at A1 = (0, 1), goes east with "
       "weight x1, north, east with weight x2, and north to B1 = (2, 3). Path P2 starts at A2 = (-2, 1), goes north, "
       "east with weight x2, north, and east with weight x3 to B2 = (0, 3). The two paths have no common dot.")


def at(p):
    return p[0] * U, (p[1] - 1) * U


@figure("d6-schf-paths", size=(FULL, 1.9), alt=ALT)
def paths(c):
    for z in ZS:
        for v in range(1, N + 1):
            c.point(at((z, v)), color="muted", r=1.0)
    for v in range(1, N + 1):
        c.label((ZS[0] * U - 0.45, (v - 1) * U), str(v), pos="center", size="small", color="muted")
    for (pts, east), col in zip(P, ("series1", "series2")):
        c.path([at(p) for p in pts], color=col, width=style.CURVE)
        for p, q in east:
            m = at(((p[0] + q[0]) / 2, p[1]))
            c.label((m[0], m[1] + 0.15), f"x_{p[1]}", pos="center", size="scriptsize", color=col)
    for name, p, pos in (("A_1", (0, 1), "below"), ("A_2", (-2, 1), "below"), ("B_1", (2, 3), "above"),
                         ("B_2", (0, 3), "above")):
        c.point(at(p), label=name, pos=pos, color="ink", size="small")
