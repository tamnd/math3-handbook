"""D13, Chapter 11, fig:ttp-reliability. Three networks whose edges work with probability p, and the probability that
the working edges connect all vertices: two edges in series give p^2, two edges in parallel give 2p - p^2, and a
triangle gives 3p^2 - 2p^3. Checked below by summing over all sets of working edges, with exact fractions at
p = 0, 1/5, ..., 1, and against q^(m - n + 1) p^(n - 1) T(1, 1/q) with the Tutte polynomials x^2, x + y and
x^2 + x + y of the three networks."""

from fractions import Fraction
from itertools import combinations

from mhb.figlib import figure

NETS = {"series": ([0, 1, 2], [(0, 1), (1, 2)]), "parallel": ([0, 1], [(0, 1), (0, 1)]),
        "triangle": ([0, 1, 2], [(0, 1), (1, 2), (0, 2)])}
FORMULA = {"series": lambda p: p ** 2, "parallel": lambda p: 2 * p - p ** 2,
           "triangle": lambda p: 3 * p ** 2 - 2 * p ** 3}
TUTTE = {"series": lambda x, y: x ** 2, "parallel": lambda x, y: x + y, "triangle": lambda x, y: x ** 2 + x + y}


def connected(vs, edges):
    comp = {v: v for v in vs}

    def find(v):
        while comp[v] != v:
            v = comp[v]
        return v
    for u, v in edges:
        comp[find(u)] = find(v)
    return len({find(v) for v in vs}) == 1


for key, (vs, es) in NETS.items():
    m, n = len(es), len(vs)
    for k in range(6):
        p = Fraction(k, 5)
        q = 1 - p
        rel = sum(p ** len(A) * q ** (m - len(A)) for j in range(m + 1) for A in combinations(es, j)
                  if connected(vs, A))
        assert rel == FORMULA[key](p)
        if q:
            assert rel == q ** (m - n + 1) * p ** (n - 1) * TUTTE[key](1, 1 / q)

LABEL = {"series": "p^2", "parallel": "2p - p^2", "triangle": "3p^2 - 2p^3"}

ALT = ("Left: three small networks above their formulas: a path of two edges, with p^2; two vertices joined by two "
       "parallel edges, with 2p - p^2; a triangle, with 3p^2 - 2p^3. Right: the graphs of the three functions for p "
       "from 0 to 1. All three curves start at 0 and end at 1; the curve of the parallel edges is the highest, the "
       "curve of the triangle is in the middle, and the curve of the series edges is the lowest.")


@figure("d13-ttp-reliability", size=(5.0, 1.9), aspect="equal", alt=ALT)
def reliability(c):
    # the networks
    c.segment((0.0, 1.0), (0.45, 1.0), color="ink", width=0.9)
    c.segment((0.45, 1.0), (0.9, 1.0), color="ink", width=0.9)
    for x in (0.0, 0.45, 0.9):
        c.point((x, 1.0), r=1.3)
    c.path([(1.4, 1.0), (1.65, 1.15), (1.9, 1.0)], color="ink", width=0.9, smooth=True)
    c.path([(1.4, 1.0), (1.65, 0.85), (1.9, 1.0)], color="ink", width=0.9, smooth=True)
    for x in (1.4, 1.9):
        c.point((x, 1.0), r=1.3)
    tri = [(2.4, 0.8), (2.9, 0.8), (2.65, 1.233)]
    c.polygon(tri, color="ink", width=0.9)
    for p in tri:
        c.point(p, r=1.3)
    for x, key in [(0.45, "series"), (1.65, "parallel"), (2.65, "triangle")]:
        c.label((x, 0.55), LABEL[key], pos="center", size="scriptsize")
    # the plot: p from 0 to 1 drawn on [3.5, 5.0], values on [0, 1.5]
    ox, sx, sy = 3.5, 1.5, 1.5
    c.arrow((ox, 0), (ox + sx + 0.15, 0), color="muted", width=0.6)
    c.arrow((ox, 0), (ox, sy + 0.15), color="muted", width=0.6)
    c.label((ox + sx + 0.15, 0), "p", pos="right", size="scriptsize")
    for t in (0, 1):
        c.label((ox + sx * t, 0), str(t), pos="below", size="scriptsize")
    c.label((ox, sy), "1", pos="left", size="scriptsize")
    c.segment((ox, sy), (ox + sx, sy), color="light", width=0.4)
    for key, dash in [("series", "dashed"), ("parallel", "solid"), ("triangle", "dotted")]:
        pts = [(ox + sx * k / 40, sy * FORMULA[key](k / 40)) for k in range(41)]
        c.curve(pts, color="accent", width=1.1, dash=dash)
    c.label((ox + sx * 0.3, sy * FORMULA["parallel"](0.3)), "2p - p^2", pos="above left", size="scriptsize")
    c.label((ox + sx * 0.75, sy * FORMULA["series"](0.75)), "p^2", pos="below right", size="scriptsize")
