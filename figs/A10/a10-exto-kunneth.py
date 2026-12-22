"""A10, Chapter 5, fig:exto-kunneth. The two sums for the complex Z -2-> Z -0-> Z of the projective plane with itself.

A group is given by its cyclic orders (0 stands for Z). The program finds the tensor and Tor groups with gcd, and it
compares the rank with the Euler number of the product.
"""

from math import gcd

from mhb.figlib import FULL, figure

H = {0: [0], 1: [2], 2: []}


def tensor(a, b):
    return [g for g in (gcd(m, n) for m in a for n in b) if g != 1]


def tor(a, b):
    return [g for g in (gcd(m, n) for m in a for n in b if m and n) if g != 1]


DOT = {(p, q): tensor(H[p], H[q]) for p in H for q in H if tensor(H[p], H[q])}
RING = {(p, q): tor(H[p], H[q]) for p in H for q in H if tor(H[p], H[q])}
TOTAL = {n: [[g for (p, q), G in D.items() if p + q == n - s for g in G] for s, D in ((0, DOT), (1, RING))]
         for n in range(5)}
assert TOTAL == {0: [[0], []], 1: [[2, 2], []], 2: [[2], []], 3: [[], [2]], 4: [[], []]}
assert sum((-1) ** n * sum(g == 0 for part in t for g in part) for n, t in TOTAL.items()) == (1 - 1 + 1) ** 2


def name(G):
    if not G:
        return "0"
    s = r"\mathbb{Z}" if G[0] == 0 else r"\mathbb{Z}/2"
    return s if len(G) == 1 else f"({s})^{len(G)}"


ALT = ("Left: a grid with p and q from 0 to 2 and two dashed grey diagonals p + q = 1, 2. Dots stand at (0, 0), (1, "
       "0), (0, 1) and (1, 1), and a colored ring goes around the dot at (1, 1). Right: a table of H_n. The dots "
       "give Z for n = 0, (Z/2) squared for n = 1 and Z/2 for n = 2. The ring gives Z/2 for n = 3, and H_4 is 0.")


@figure("a10-exto-kunneth", size=(FULL, 2.4), alt=ALT)
def kunneth(c):
    c.grid(0, 2, 0, 2)
    c.arrow((0, 0), (2.5, 0), width=0.7, color="muted")
    c.arrow((0, 0), (0, 2.5), width=0.7, color="muted")
    c.label((2.5, 0), "p", pos="right", color="muted")
    c.label((0, 2.5), "q", pos="above", color="muted")
    for k in range(3):
        c.label((k, -0.12), str(k), pos="below", size="small", color="muted")
        c.label((-0.12, k), str(k), pos="left", size="small", color="muted")
    for s in (1, 2):
        c.segment((-0.0, s), (s, 0), color="muted", width=0.7, dash="dashed")
    for v in DOT:
        c.point(v, r=2.6)
    for v in RING:
        c.point(v, r=5.4, hollow=True, color="accent")
        c.point(v, r=2.6)
    x = (4.0, 5.1, 6.4, 7.6)
    y0 = 2.35
    c.label((x[0], y0), "n", pos="center", color="muted")
    c.point((x[1], y0), r=2.6)
    c.point((x[2], y0), r=5.4, hollow=True, color="accent")
    c.label((x[3], y0), "H_n", pos="center")
    c.segment((3.7, 2.08), (8.1, 2.08), color="muted", width=0.6)
    for n, (a, b) in TOTAL.items():
        y = 1.8 - 0.45 * n
        c.label((x[0], y), str(n), pos="center", color="muted")
        if a:
            c.label((x[1], y), name(a), pos="center")
        if b:
            c.label((x[2], y), name(b), pos="center", color="accent")
        c.label((x[3], y), name(a + b), pos="center")
