"""C7, Chapter 9, fig:subm-opening. Three projects and three machines as a network, with its smallest cut.

The program finds the smallest cut by a complete search and compares it with the table of the eight sets of projects."""

from itertools import product

from mhb.figlib import FULL, figure, tint

GAIN = {"1": 8, "2": 5, "3": 4}
COST = {"A": 6, "B": 4, "C": 5}
NEED = {"1": "AB", "2": "A", "3": "BC"}
ARCS = [("s", p, g) for p, g in GAIN.items()] + [(p, m, None) for p in NEED for m in NEED[p]] + [(m, "t", c) for m, c in COST.items()]
NODES = list(GAIN) + list(COST)


def cut(S):
    out = [(p, q, c) for p, q, c in ARCS if p in S and q not in S]
    return None if any(c is None for *_, c in out) else sum(c for *_, c in out)


CUTS = {}
for bits in product((0, 1), repeat=6):
    S = frozenset(["s"] + [v for v, b in zip(NODES, bits) if b])
    if cut(S) is not None:
        CUTS[S] = cut(S)
BEST = min(CUTS, key=CUTS.get)
assert sorted(BEST) == ["1", "2", "A", "B", "s"] and CUTS[BEST] == 14
assert [S for S in CUTS if CUTS[S] == 14] == [BEST]


def profit(P):
    return sum(GAIN[p] for p in P) - sum(COST[m] for m in COST if any(m in NEED[p] for p in P))


assert max(profit([p for p, b in zip("123", bits) if b]) for bits in product((0, 1), repeat=3)) == 3 == 17 - 14

AT = {"s": (0, 1), "1": (1.7, 2), "2": (1.7, 1), "3": (1.7, 0), "A": (3.9, 2), "B": (3.9, 1), "C": (3.9, 0), "t": (5.6, 1)}
ALT = ("A network from left to right. The vertex s has arcs to the projects 1, 2, 3 with the numbers 8, 5, 4. Project 1 has arcs to the "
       "machines A and B, project 2 to A, project 3 to B and C, all without a number. The machines A, B, C have arcs to t with the numbers "
       "6, 4, 5. The vertices s, 1, 2, A, B are filled with color. The arcs from s to 3, from A to t and from B to t are thick.")


@figure("c7-subm-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    c.view(-0.4, 6.0, -0.4, 2.4)
    for p, q, cap in ARCS:
        (x0, y0), (x1, y1) = AT[p], AT[q]
        d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        r = 0.24 / d
        a, b = (x0 + r * (x1 - x0), y0 + r * (y1 - y0)), (x1 - r * (x1 - x0), y1 - r * (y1 - y0))
        on = p in BEST and q not in BEST
        c.arrow(a, b, color="accent" if on else "muted", width=2.0 if on else 0.9)
        if cap is not None:
            m = ((x0 + x1) / 2, (y0 + y1) / 2)
            c.circle(m, 0.13, color="white", fill="white", width=0.1)
            c.label(m, str(cap), pos="center", color="accent" if on else "ink", size="footnotesize")
    for v, p in AT.items():
        c.circle(p, 0.22, color="ink", fill=tint("accent", 0.72) if v in BEST else "white", width=0.9)
        c.label(p, v if v in "123st" else r"\mathrm{" + v + "}", pos="center", size="footnotesize")
