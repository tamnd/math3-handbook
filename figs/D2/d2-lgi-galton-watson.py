"""D2, Chapter 12, fig:lgi-galton-watson. A Galton-Watson tree with the Poisson offspring law of mean 1.

The method: the numbers of children below were drawn from the Poisson law with mean 1, member by member in the order
of the generations, until the family died out; the draw was kept as data. The program builds the tree from them,
checks that the family has 24 members in 7 generations with the sizes Z_0, ..., Z_6 = 1, 5, 6, 4, 4, 2, 2, and that
the last generation has no children. Leaves of the plane tree sit at consecutive places and a parent above the mean
of its children. The generations alternate between two colours, and the sizes Z_n are written at the left.
"""

from mhb.figlib import FULL, figure, style

KIDS_BFS = [5, 0, 1, 2, 3, 0, 1, 2, 1, 0, 0, 0, 0, 1, 2, 1, 0, 1, 0, 1, 1, 1, 0, 0]
KIDS = {}
GEN = {0: 0}
nxt = 1
for v, c in enumerate(KIDS_BFS):
    KIDS[v] = list(range(nxt, nxt + c))
    for u in KIDS[v]:
        GEN[u] = GEN[v] + 1
    nxt += c
assert nxt == len(KIDS_BFS) == 24
Z = [sum(1 for g in GEN.values() if g == n) for n in range(max(GEN.values()) + 1)]
assert Z == [1, 5, 6, 4, 4, 2, 2]
assert all(not KIDS[v] for v in GEN if GEN[v] == 6)

POS = {}
PLACE = [0.0]


def place(v):
    if not KIDS[v]:
        POS[v] = PLACE[0]
        PLACE[0] += 1
    else:
        for u in KIDS[v]:
            place(u)
        POS[v] = sum(POS[u] for u in KIDS[v]) / len(KIDS[v])


place(0)
COLS = ["series1", "series2"]
ALT = ("A tree with 24 nodes drawn in seven levels from the root at the top. The levels have 1, 5, 6, 4, 4, 2 and 2 nodes, "
       "and these numbers Z_0 to Z_6 are written at the left. The levels alternate between blue and orange. Many nodes "
       "have no children; the longest line of descent goes down six generations.")


@figure("d2-lgi-galton-watson", size=(FULL * 0.85, 2.4), alt=ALT)
def gw(c):
    sx, sy = 0.32, 0.36
    for v, us in KIDS.items():
        for u in us:
            c.segment((POS[v] * sx, -GEN[v] * sy), (POS[u] * sx, -GEN[u] * sy), color="ink", width=style.VECTOR)
    for v in KIDS:
        col = COLS[GEN[v] % 2]
        c.circle((POS[v] * sx, -GEN[v] * sy), 0.075, color=col, width=style.CTRL, fill=f"{col}!20")
    for n, z in enumerate(Z):
        c.label((-0.55, -n * sy), f"Z_{{{n}}} = {z}", pos="center", size="footnotesize")
