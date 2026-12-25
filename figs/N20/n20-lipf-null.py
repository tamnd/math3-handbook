"""N20, Chapter 2, fig:lipf-null. Open sets around the Cantor set, and the function whose slopes oscillate there.

G_1, G_2 and G_3 are the intervals of the levels 0, 4 and 8 of the Cantor set, each made longer by one percent at both ends. The
program checks that G_(k+1) is in G_k and fills less than a quarter of each interval of G_k, and that f has a slope below -1/2
over the interval of G_1 and above 1/2 over each interval of G_2.
"""

import math

from mhb.figlib import FULL, figure

E = 0.01


def level(n):
    """The left ends of the 2^n closed intervals of length 3^(-n)."""
    out = [0.0]
    for k in range(1, n + 1):
        out = [a + s * 2 / 3 ** k for a in out for s in (0, 1)]
    return sorted(out)


def opened(n):
    return [(a - E * 3.0 ** -n, a + (1 + E) * 3.0 ** -n) for a in level(n)]


G = [opened(0), opened(4), opened(8)]
assert [len(g) for g in G] == [1, 16, 256]
for g in G:
    assert all(p[1] < q[0] for p, q in zip(g, g[1:]))
for big, small in zip(G, G[1:]):
    for a, b in big:
        inside = [(p, q) for p, q in small if a < p and q < b]
        assert len(inside) == 16 and sum(q - p for p, q in inside) < (b - a) / 4


def height(x):
    """The integral of h from the left end of G_1, with h = -1, 1, -1 on G_1, G_2, G_3 without the next set."""
    lengths = [sum(max(min(x, q) - p, 0) for p, q in g) for g in G]
    return -lengths[0] + 2 * lengths[1] - 2 * lengths[2]


POINTS = sorted({e for g in G for i in g for e in i})
GRAPH = [(x, height(x)) for x in POINTS]
assert all(abs(q[1] - p[1]) <= (q[0] - p[0]) * (1 + 1e-6) for p, q in zip(GRAPH, GRAPH[1:]))
(a1, b1), = G[0]
assert (height(b1) - height(a1)) / (b1 - a1) < -0.5
assert all((height(b) - height(a)) / (b - a) > 0.5 for a, b in G[1])
ZOOM = 22
A, B = G[1][8]                                 # the first interval of G_2 in the right half
assert math.isclose(A, 2 / 3 - E / 81)
PART = [(x, y) for x, y in GRAPH if A - 0.0035 <= x <= B + 0.0035]
PART = [(A - 0.0035, height(A - 0.0035))] + PART + [(B + 0.0035, height(B + 0.0035))]
ALT = ("Two panels. (a) Three rows of intervals. The first is one interval, the second has 16 short intervals in "
       "four groups, and the third has 256 very short ones, which look like groups of thin lines. (b) A falling "
       "graph with 16 short steps upward. A frame shows one step enlarged: there the graph rises, with 16 short "
       "steps downward.")


@figure("n20-lipf-null", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.view(-0.13, 1.04, -0.4, 3.0)
    for k, g in enumerate(G):
        y = 2.2 - k
        one.label((-0.02, y + 0.2), f"G_{k + 1}", pos="left", gap=2)
        for a, b in g:
            one.path([(a, y), (b, y), (b, y + 0.4), (a, y + 0.4)], color="accent", width=0.05, closed=True, fill="accent")
    one.path([(0, -0.05), (1, -0.05)], color="ink", width=0.5)
    for x, name in ((0, "0"), (1, "1")):
        one.segment((x, -0.12), (x, 0.02), color="ink", width=0.5)
        one.label((x, -0.12), name, pos="below", size="footnotesize", gap=2)
    two.axes(0, 1, -0.75, 0, xlabel="x", ylabel="", xticks=[1], xticklabels=[""], yticks=[-0.5], yticklabels=[r"-\frac12"],
             zero="", over=0.08)
    two.label((0, 0), "0", pos="above left", size="footnotesize", gap=2)
    two.label((1, 0), "1", pos="above", size="footnotesize", gap=3)
    base = height(0.0)
    two.path([(x, y - base) for x, y in GRAPH], color="accent", width=1.1)
    x0, y0 = PART[0]
    bottom = min(y for _, y in PART)
    lift = [(0.55 + ZOOM * (x - x0), -0.30 + ZOOM * (y - bottom)) for x, y in PART]
    w = max(x for x, _ in lift)
    lo, hi = min(y for _, y in lift) - 0.03, max(y for _, y in lift) + 0.03
    two.path([(0.53, lo), (w + 0.02, lo), (w + 0.02, hi), (0.53, hi)], color="muted", width=0.5, closed=True)
    two.path(lift, color="accent", width=1.1)
    here = (A, height(A) - base)
    two.point(here, r=1.4)
    two.segment(here, (0.6, lo), color="muted", width=0.5)
