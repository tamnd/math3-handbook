"""G14, Chapter 5, fig:sdua-repartition. Principal parts at three points of a curve and the exact sequence with H^1."""

import numpy as np

from mhb.figlib import FULL, figure

PARTS = [(1.3, {2: 1, 1: 3}), (4.1, {1: 2}), (6.9, {3: 1})]        # the place, and the coefficient of t^{-e} for each e


def curve(x):
    return 0.28 * np.sin(1.15 * x)


def tex(j, part):
    terms = [("" if a == 1 else str(a)) + f"t_{j}^{{-{e}}}" for e, a in sorted(part.items(), reverse=True)]
    return " + ".join(terms)


assert tex(1, PARTS[0][1]) == "t_1^{-2} + 3t_1^{-1}"
LINE = np.linspace(-0.4, 8.6, 200)

ALT = ("A curve C with three marked points P_1, P_2, P_3. A dashed vertical line at each point is the "
       "asymptote of a graph with a pole. At P_1 both branches go up. At P_2 and P_3 the right branch goes up and the "
       "left branch goes down. Above stand the principal parts t_1^{-2} + 3t_1^{-1}, 2t_2^{-1} and t_3^{-3}. "
       "Below the curve there is the sequence K, sum of K/O_{C, P}, H^1(C, O_C), 0 with arrows from left to right.")


@figure("g14-sdua-repartition", size=(FULL, 3.0), alt=ALT)
def repartition(c):
    c.polyline([(x, curve(x)) for x in LINE], color="ink", width=1.4)
    c.label((8.65, curve(8.6)), "C", pos="right", size="small")
    for j, (x, part) in enumerate(PARTS, 1):
        y = curve(x)
        odd = max(part) % 2 == 1                  # near a pole of odd order the sign changes
        c.segment((x, y - 1.6 if odd else y), (x, 2.1), color="muted", width=0.7, dash="dashed")
        for side in (-1, 1):
            up = side ** max(part)
            s = np.linspace(0.13, 0.75, 40)
            c.polyline([(x + side * a, y + up * (0.32 + 0.19 / a - 0.19 / 0.75)) for a in s], color="accent", width=1.2)
        c.point((x, y), color="ink", r=2.4)
        c.label((x + 0.05, y - 0.08), f"P_{j}", pos="below right", size="small")
        c.label((x, 2.15), tex(j, part), pos="above", size="small", color="accent")
    y = -2.45
    nodes = [(0.0, "K", 0.3), (3.1, r"\bigoplus_P K/\mathcal{O}_{C, P}", 1.25),
             (6.6, r"H^1(C, \mathcal{O}_C)", 0.95), (8.6, "0", 0.2)]
    for (x, words, w), nxt in zip(nodes, nodes[1:] + [None]):
        c.label((x, y), words, pos="center", size="small", color="accent" if w > 1 else "ink")
        if nxt:
            c.arrow((x + w, y), (nxt[0] - nxt[2], y), width=0.9)
    c.label((5.0, y + 0.02), r"\delta", pos="above", size="small")
