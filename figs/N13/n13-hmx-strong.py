"""N13, Chapter 1, fig:hmx-strong. Three level sets of the strong maximal function of the unit square.

M_s 1_[0,1]^2 (x, y) = m(x) m(y) with m = 1 on [0, 1], m(t) = 1/t for t > 1 and m(t) = 1/(1 - t) for t < 0. The set
where it is above alpha has the area 1 + (4/alpha) log(1/alpha): 6.55, 23.18 and 67.54 for alpha = 1/2, 1/4, 1/8. In the
quadrant x, y > 1 its boundary is the hyperbola xy = 1/alpha. The program checks the areas by the midpoint rule.
"""

import math

from mhb.figlib import FULL, figure

HEIGHTS = (0.5, 0.25, 0.125)


def m(t):
    return 1.0 if 0 <= t <= 1 else 1 / max(t, 1 - t)


def area(alpha):
    return 1 + 4 / alpha * math.log(1 / alpha)


def area_num(alpha, n=20000):
    a, b = 1 - 1 / alpha, 1 / alpha
    h = (b - a) / n
    return sum(2 * m(a + (k + 0.5) * h) / alpha - 1 for k in range(n)) * h


assert [round(area(a), 2) for a in HEIGHTS] == [6.55, 23.18, 67.54]
assert all(abs(area(a) - area_num(a)) < 1e-3 for a in HEIGHTS)


def boundary(alpha, n=60):
    s = 1 / alpha
    arc = [(s ** (1 - k / n), s ** (k / n)) for k in range(n + 1)]       # from (s, 1) to (1, s)
    pts = list(arc)
    pts += [(1 - x, y) for x, y in reversed(arc)]
    pts += [(1 - x, 1 - y) for x, y in arc]
    pts += [(x, 1 - y) for x, y in reversed(arc)]
    assert all(abs(m(x) * m(y) - alpha) < 1e-9 for x, y in pts)
    return pts


def shoelace(p):
    return abs(sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p)))) / 2


assert all(abs(shoelace(boundary(a, 2000)) - area(a)) < 1e-3 for a in HEIGHTS)

ALT = ("The unit square and three nested star-shaped sets around it. Each has four arms along the axes and curved sides "
       "between them. The arms of the largest set reach from -7 to 8 and are thin at their ends.")


@figure("n13-hmx-strong", size=(FULL * 0.95, 2.9), alt=ALT)
def strong(c):
    for a, k in zip(reversed(HEIGHTS), (0.15, 0.3, 0.5)):
        c.region(boundary(a), color="accent", k=k)
    for a in HEIGHTS:
        c.polygon(boundary(a), color="accent", width=0.8)
    c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], fill="white", color="ink", width=0.8)
    c.axes(-7.6, 8.4, -7.6, 8.4, xlabel="x_1", ylabel="x_2", xticks=[-7, -3, 2, 4, 8], yticks=[-7, -3, 2, 4, 8],
           over=0.6, zero="")
    for a, tex in zip(HEIGHTS, (r"\tfrac12", r"\tfrac14", r"\tfrac18")):
        r = math.sqrt(1 / a)
        c.label((r, r), tex, pos="above right", size="scriptsize", color="accent", gap=1.5)
