"""D4, Chapter 4, fig:gnp-thresholds. The probability of a triangle, of a K_4 and of connectivity in G(200, p).

The method: for each of 200 trials the program draws one uniform number for each pair of 200 vertices, from a
generator with the seed 2026, and adds the pairs in the order of their numbers. The graph at p is the set of pairs
with a number at most p, as in the coupling of Section 4.2, so each trial gives the least p at which a triangle, a
K_4 and connectivity appear. The curves are the fractions of trials with these values at most p. The program checks
that each curve grows from at most 0.05 to at least 0.95 on the range of the plot, and the values of p at
which the curves pass 1/2.
"""

import math
import random

from mhb.figlib import FULL, figure, style

N, TRIALS = 200, 200
X0, X1 = -3.0, -0.7


def hitting(rng):
    """The least p at which the graph has a triangle, a K_4, and is connected."""
    us = sorted((rng.random(), u, v) for v in range(N) for u in range(v))
    nbr = [0] * N
    parent = list(range(N))
    comps = N
    tri = k4 = conn = None

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for x, u, v in us:
        common = nbr[u] & nbr[v]
        if tri is None and common:
            tri = x
        if k4 is None and common:
            c = common
            while c:
                w = (c & -c).bit_length() - 1
                if nbr[w] & common:
                    k4 = x
                    break
                c &= c - 1
        nbr[u] |= 1 << v
        nbr[v] |= 1 << u
        a, b = find(u), find(v)
        if a != b:
            parent[a] = b
            comps -= 1
            if comps == 1:
                conn = x
        if tri is not None and k4 is not None and conn is not None:
            return tri, k4, conn
    return tri, k4, conn


RNG = random.Random(2026)
HITS = [hitting(RNG) for _ in range(TRIALS)]
XS = [X0 + (X1 - X0) * i / 230 for i in range(231)]


def frac(j, p):
    return sum(h[j] <= p for h in HITS) / TRIALS


CURVES = [[(x, frac(j, 10 ** x)) for x in XS] for j in range(3)]
for pts in CURVES:
    assert pts[0][1] <= 0.05 and pts[-1][1] >= 0.95
    assert all(a[1] <= b[1] for a, b in zip(pts, pts[1:]))
HALF_AT = [min(x for x, y in pts if y >= 0.5) for pts in CURVES]
assert [round(10 ** h, 3) for h in HALF_AT] == [0.009, 0.048, 0.03]
MARKS = [(math.log10(1 / N), "1/n"), (math.log10(math.log(N) / N), r"\ln n / n")]

ALT = ("A plot of three rising curves against p, on a logarithmic axis from 0.001 to 0.2. The curve for a triangle "
       "rises slowly and passes 1/2 near p = 0.009. The curve for connectivity rises steeply and passes 1/2 near "
       "p = 0.03. The curve for K_4, dashed, rises slowly and passes 1/2 near p = 0.048. Marks on the axis show 1/n "
       "and ln n / n for n = 200.")


@figure("d4-gnp-thresholds", size=(FULL, 2.3), aspect="auto", alt=ALT)
def thresholds(c):
    c.axes(X0, X1, 0, 1, xlabel="p", ylabel="", xticks=[-3, -2, -1], yticks=[0.5, 1],
           xticklabels=["0.001", "0.01", "0.1"], origin=(X0, 0))
    style_of = (("series1", "solid"), ("series3", "dashed"), ("series2", "solid"))
    for j, (col, dash) in enumerate(style_of):
        c.curve(CURVES[j], color=col, dash=dash)
    c.text((min(CURVES[0], key=lambda q: abs(q[1] - 0.75))[0] - 0.02, 0.75), "triangle", pos="left", size="footnotesize", color="series1")
    c.text((HALF_AT[2] - 0.04, 0.5), "connected", pos="left", size="footnotesize", color="series2")
    c.label((HALF_AT[1], 0.5), "K_4", pos="right", size="footnotesize", color="series3")
    for x, name in MARKS:
        c.segment((x, 0), (x, 1), color="light", width=style.CTRL)
        c.label((x, 1), name, pos="above", size="scriptsize", color="muted")
