"""D12, Chapter 12, fig:ckl-opening. The tree of reductions proved in the chapter.

Each node is a problem and each arrow a reduction. The Cook-Levin theorem reduces every problem in NP to CNF-SAT,
3-SAT follows, and four gadget reductions lead from 3-SAT to independent set, 3-colouring, the directed Hamiltonian
cycle and subset sum. The rest come from Chapter 11 and the corollaries. The program checks that the edges form a
tree rooted at NP, so that each problem has one path of reductions from NP.
"""

from mhb.figlib import FULL, figure, style, tint

NODES = {
    "NP": (2.65, 3.0),
    "CNF-SAT": (2.65, 2.4),
    "3-SAT": (2.65, 1.8),
    "INDEPENDENT-SET": (0.85, 1.2),
    "3-COLOURING": (2.25, 1.2),
    "DIR-HAM-CYCLE": (3.3, 1.2),
    "SUBSET-SUM": (4.5, 1.2),
    "CLIQUE": (0.35, 0.6),
    "VERTEX-COVER": (1.2, 0.6),
    "k-COLOURING": (2.25, 0.6),
    "HAM-CYCLE": (3.25, 0.6),
    "KNAPSACK": (4.17, 0.6),
    "PARTITION": (5.0, 0.6),
    "HAM-PATH": (2.85, 0.0),
    "TSP": (3.75, 0.0),
}
EDGES = [("NP", "CNF-SAT"), ("CNF-SAT", "3-SAT"), ("3-SAT", "INDEPENDENT-SET"), ("3-SAT", "3-COLOURING"),
         ("3-SAT", "DIR-HAM-CYCLE"), ("3-SAT", "SUBSET-SUM"), ("INDEPENDENT-SET", "CLIQUE"),
         ("INDEPENDENT-SET", "VERTEX-COVER"), ("3-COLOURING", "k-COLOURING"), ("DIR-HAM-CYCLE", "HAM-CYCLE"),
         ("HAM-CYCLE", "HAM-PATH"), ("HAM-CYCLE", "TSP"), ("SUBSET-SUM", "KNAPSACK"), ("SUBSET-SUM", "PARTITION")]
GADGET = {("3-SAT", x) for x in ("INDEPENDENT-SET", "3-COLOURING", "DIR-HAM-CYCLE", "SUBSET-SUM")}

parents = {}
for u, v in EDGES:
    assert v not in parents
    parents[v] = u
assert set(parents) | {"NP"} == set(NODES) and len(EDGES) == len(NODES) - 1

ALT = ("A tree of problems connected by arrows pointing down. NP points to CNF-SAT, labelled Cook-Levin, and CNF-SAT "
       "points to 3-SAT. From 3-SAT four arrows in the accent colour lead to INDEPENDENT-SET, 3-COLOURING, "
       "DIR-HAM-CYCLE and SUBSET-SUM. INDEPENDENT-SET points to CLIQUE and VERTEX-COVER, 3-COLOURING to "
       "k-COLOURING, DIR-HAM-CYCLE to HAM-CYCLE, which points to HAM-PATH and TSP, and SUBSET-SUM points to "
       "KNAPSACK and PARTITION.")

H = 0.13


@figure("d12-ckl-opening", size=(FULL, 2.9), alt=ALT)
def opening(c):
    for u, v in EDGES:
        (x0, y0), (x1, y1) = NODES[u], NODES[v]
        hot = (u, v) in GADGET
        c.arrow((x0, y0 - H), (x1, y1 + H), color="accent" if hot else "ink",
                width=style.CURVE if hot else style.CTRL)
    c.text((2.75, 2.7), "Cook-Levin", pos="right", size="scriptsize", color="muted")
    for name, (x, y) in NODES.items():
        w = 0.072 * len(name) + 0.14
        root = name == "NP"
        c.rounded_rect(x - w / 2, y - H, x + w / 2, y + H, 0.06, color="ink", width=style.CTRL,
                       fill=tint("accent", 0.85) if root else "white")
        c.text((x, y), name, pos="center", size="scriptsize")
