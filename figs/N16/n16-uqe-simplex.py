"""N16, Chapter 5, fig:uqe-simplex. The invariant measures of a map with two fixed points and one cycle of length 2.

A measure has the weights (s, t, u) on a, b and the cycle {c, d}. The program asserts that the weights are positive or
zero with the sum 1, and that the measures with these weights are invariant.
"""

import math

from mhb.figlib import FULL, figure, tint

T = {"a": "a", "b": "b", "c": "d", "d": "c"}
SHOWN = [(0.5, 0.5, 0.0), (0.4, 0.1, 0.5), (1 / 3, 1 / 3, 1 / 3)]
for s, t, u in SHOWN:
    assert min(s, t, u) >= 0 and abs(s + t + u - 1) < 1e-12
    mu = {"a": s, "b": t, "c": u / 2, "d": u / 2}
    assert all(abs(sum(mu[y] for y in T if T[y] == x) - mu[x]) < 1e-12 for x in T)
P = {"a": (0.0, 0.0), "b": (4.0, 0.0), "c": (2.0, 2 * math.sqrt(3))}

ALT = ("Left: the points a and b with a loop at each one, and the points c and d with two arrows between them. Right: "
       "a triangle of measures. The corners are the point masses at a and b and the uniform measure on c and d. Three "
       "points of the triangle have small bar charts with their weights.")


@figure("n16-uqe-simplex", size=(FULL * 0.9, 2.3), panels=2, share=False, ratios=(1, 1.35), alt=ALT)
def simplex(left, right):
    for x, name in ((0.0, "a"), (1.6, "b")):
        left.point((x, 2.1), color="ink")
        left.label((x, 2.1), name, pos="below", gap=4)
        left.arc((x, 2.45), 0.32, -65, 245, color="accent", width=0.9, arrow="->")
    left.point((0, 0.5), color="ink")
    left.point((1.6, 0.5), color="ink")
    left.label((0, 0.5), "c", pos="left", gap=4)
    left.label((1.6, 0.5), "d", pos="right", gap=4)
    top = [(0.12 + 1.36 * k / 20, 0.56 + 0.3 * math.sin(math.pi * k / 20)) for k in range(21)]
    low = [(1.6 - x, 1.0 - y) for x, y in top]
    left.polyline(top, color="accent", width=0.9, arrow="->")
    left.polyline(low, color="accent", width=0.9, arrow="->")

    right.polygon([P["a"], P["b"], P["c"]], fill=tint("accent", 0.88), color="accent", width=0.9)
    for p in P.values():
        right.point(p, color="accent", r=2.2)
    right.label(P["a"], r"\delta_a", pos="below", gap=4)
    right.label(P["b"], r"\delta_b", pos="below", gap=4)
    right.label(P["c"], r"\tfrac12(\delta_c + \delta_d)", pos="right", gap=5)
    for w in SHOWN:
        x, y = (sum(s * P[k][i] for s, k in zip(w, "abc")) for i in (0, 1))
        right.point((x, y), color="ink", r=1.5)
        x0, y0 = x + 0.14, y + 0.08
        for i, h in enumerate(w):
            q = x0 + 0.2 * i
            right.segment((q, y0), (q + 0.16, y0), color="ink", width=0.4)
            if h:
                right.polygon([(q, y0), (q + 0.16, y0), (q + 0.16, y0 + 0.8 * h), (q, y0 + 0.8 * h)],
                              fill=tint("ink", 0.35), color="ink", width=0.3)
